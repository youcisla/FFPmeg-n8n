"""Video provider protocol, KIE adapter, scripted mock, and capability selector.

The KIE adapter keeps the existing payload shape and submit/poll semantics; it adds no new
network behaviour. The mock adapter exists so failure paths can be exercised offline.
"""

import pipeline
import provider_caps


class ProviderError(RuntimeError):
    pass


class KieAdapter:
    name = "kie"
    is_paid_transport = True

    def __init__(self, api_key=None):
        self.api_key = api_key
    idempotent = False          # createTask has no idempotency key; duplicate submit = duplicate spend
    terminal_failure = "KIE task failed:"   # poll_task raises this prefix for state == fail

    def check(self, model, seconds, ref_video_seconds, ref_videos):
        provider_caps.check_request(
            model, seconds, ref_videos=ref_videos,
            ref_video_seconds=ref_video_seconds, for_spend=True)

    def quote(self, model, seconds, ref_video_seconds):
        return provider_caps.quote(model, seconds, ref_video_seconds)

    def payload(self, prompt, model, seconds, video_url, images=None, audio=None,
                resolution="480p", aspect_ratio="9:16", generate_audio=False):
        # Compiling a payload spends nothing; qualification is enforced at submit.
        provider_caps.check_request(model, seconds, ref_videos=1,
                                    ref_video_seconds=seconds, for_spend=False)
        payload = {
            "model": model,
            "input": {
                "prompt": prompt,
                "reference_video_urls": [video_url],
                "duration": seconds,
                "resolution": resolution,
                "aspect_ratio": aspect_ratio,
                "generate_audio": generate_audio,
            },
        }
        if images:
            payload["input"]["reference_image_urls"] = list(images)
        if audio:
            payload["input"]["reference_audio_urls"] = list(audio)
        return payload

    def submit(self, payload, key=None):
        pipeline.refuse_paid_execution("KIE adapter submit")
        return pipeline.create_task(payload, key or self.api_key)

    def poll(self, task_id, key=None, timeout=900):
        pipeline.refuse_paid_execution("KIE adapter poll")
        return pipeline.poll_task(task_id, key or self.api_key, timeout=timeout)


class MockProvider:
    """Scripted provider for offline failure tests; never touches the network."""
    name = "mock"
    is_paid_transport = False
    idempotent = True
    terminal_failure = "mock task failed:"

    def __init__(self, outcomes=None):
        self.outcomes = list(outcomes or ["success"])
        self.submitted = []
        self.polls = 0

    def check(self, model, seconds, ref_video_seconds, ref_videos):
        provider_caps.check_request(model, seconds, ref_videos=ref_videos,
                                    ref_video_seconds=ref_video_seconds, for_spend=False)

    def quote(self, model, seconds, ref_video_seconds):
        return provider_caps.quote(model, seconds, ref_video_seconds, for_spend=False)

    def payload(self, prompt, model, seconds, video_url, images=None, audio=None,
                resolution="480p", aspect_ratio="9:16", generate_audio=False):
        return {"provider": self.name, "model": model,
                "input": {"prompt": prompt, "duration": seconds,
                          "reference_video_urls": [video_url]}}

    def submit(self, payload, key):
        self.submitted.append((key, payload))
        return "mock-" + str(len(self.submitted))

    def poll(self, task_id, key, timeout=900):
        self.polls += 1
        outcome = self.outcomes[min(self.polls - 1, len(self.outcomes) - 1)]
        if outcome == "success":
            return "https://tempfile.redpandaai.co/mock.mp4", {"creditsConsumed": 72}
        raise ProviderError(self.terminal_failure + str(outcome))


PROVIDERS = {"kie": KieAdapter, "mock": MockProvider}


def select(models, seconds, ref_video_seconds, require_paid=False):
    """Cheapest eligible model across capability entries; disabled models excluded."""
    options = []
    for model in models:
        caps = provider_caps.CAPABILITIES.get(model)
        if caps is None or caps.get("status") == "disabled":
            continue
        if require_paid and caps.get("status") != "verified":
            continue
        try:
            quote = provider_caps.quote(model, seconds, ref_video_seconds, for_spend=False)
        except provider_caps.CapabilityError:
            continue
        options.append({"model": model, "credits": quote["credits"],
                        "usd": quote["base_usd"]})
    if not options:
        raise provider_caps.CapabilityError("no eligible video model for this request")
    return min(options, key=lambda option: option["usd"])
