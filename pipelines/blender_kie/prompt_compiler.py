"""Provider-aware prompt compilation from the IR.

The compiler is pure: same IR shot + provider in, same prompt out. Reference tags are
provider-specific; only whitelisted fields contribute text.
"""

import pipeline

STYLE_SUFFIX = pipeline.STYLE_SUFFIX


def compile_shot(shot, provider, image_count=0, references=None):
    parts = []
    for key in ("prompt", "action_text", "sound", "dialogue"):
        value = shot.get(key)
        if isinstance(value, str) and value.strip():
            parts.append(value.strip())
    detail = (shot.get("camera") or {}).get("detail")
    if isinstance(detail, str) and detail.strip():
        parts.append("Camera: " + detail.strip())
    negatives = [item for item in shot.get("negative", []) if item]
    if negatives:
        parts.append("Avoid: " + ", ".join(negatives))
    legend = []
    for reference in references or []:
        legend.append(f"Reference {reference['tag']}: {reference['role']} "
                      f"{reference['entity']}.")
    if references:
        image_count = len(references)
    parts.extend(legend)
    if provider == "kie":
        if image_count:
            parts.append(" ".join(f"@image{index}" for index in range(1, image_count + 1)))
        parts.append(STYLE_SUFFIX.strip())
    elif provider == "mock":
        parts.append("[mock]")
    else:
        raise ValueError("unknown prompt provider: " + str(provider))
    return " ".join(part for part in parts if part)
