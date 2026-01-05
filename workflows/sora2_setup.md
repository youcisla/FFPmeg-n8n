# Sora2 Workflow Setup Guide

## Google Sheets Configuration

Your workflow uses **ContentLogs** Google Sheet with 3 tabs:

**Sheet ID:** `11WY9uewcvWgO4M4ivZp_uDtzv_l1AcHucmnUIEYrAZ8`

### Sheet Tabs

#### 1. ContentHistory (for reading past content)
| Date | Title | Animal | Setting | CameraStyle | Prompt |
|------|-------|--------|---------|-------------|--------|
| 2026-01-04 | Baby meets puppy | Golden Retriever | Meadow | GoPro | ... |

#### 2. SaveContent (for logging successful posts)
| Date | Title | Animal | Setting | CameraStyle | Platform | Status |
|------|-------|--------|---------|-------------|----------|--------|
| 2026-01-04 | Baby meets kitten | Tabby Kitten | Garden | iPhone | instagram | success |

#### 3. FailedPosting (for logging failed posts)
| Date | Title | Platform | Error |
|------|-------|----------|-------|
| 2026-01-04 | ... | twitter | Rate limit exceeded |

---

## Required Credentials

Configure these credentials in n8n (Settings → Credentials):

### 1. Google Sheets OAuth2
- **Type:** Google Sheets OAuth2 API
- **Nodes using it:** Get Content History, Save Successful Post, Log Failed Post
- **Setup:** Follow n8n's OAuth2 setup wizard

### 2. SerpAPI (for Google Trends)
- **Type:** HTTP Query Auth
- **Parameter name:** `api_key`
- **Get API key:** https://serpapi.com/
- **Node using it:** Get Trending Topics
- **Monthly limit:** 250 searches
- **Current usage:** ~120/month (4 posts/day × 30 days)

> [!TIP]
> If you reduce posting frequency or the API fails, the workflow will still work using built-in seasonal/rotating themes as fallback.

### 3. DeepSeek API
- **Type:** DeepSeek API
- **Node using it:** DeepSeek Chat Model1

### 4. KIE AI
- **Type:** HTTP Header Auth
- **Node using it:** Create video1, Check KIE Status, Get video1

### 5. Blotato API
- **Type:** Blotato account
- **Nodes using it:** All Post nodes (Instagram, Facebook, Twitter, TikTok, YouTube)

---

## Workflow Flow

```
Schedule Trigger (4x daily at 9, 13, 17, 20)
    ↓
Get Trending Topics (SerpAPI) → Parse Trends
    ↓
Get Content History (reads last 50 from ContentHistory tab)
    ↓
Format History for Exclusion
    ↓
Prompt Agent (generates fresh content) → Content Validator Agent (optimizes for platforms)
    ↓
Create Video (KIE AI) → Wait → Poll Status → Get Video → Upload Media
    ↓
Post to all platforms (parallel)
    ├─ Success → Save Successful Post (SaveContent tab)
    └─ Error → Log Failed Post (FailedPosting tab)
```

---

## Quick Start Checklist

- [x] ContentLogs sheet created with 3 tabs: ContentHistory, SaveContent, FailedPosting
- [ ] Add column headers to each tab (as shown above)
- [ ] Set up Google Sheets OAuth2 credential in n8n
- [ ] Set up SerpAPI credential (optional but recommended)
- [ ] Set up DeepSeek API credential
- [ ] Set up KIE AI credential
- [ ] Set up Blotato credential
- [ ] Import workflow and select credentials on each node
- [ ] Test with manual trigger first
