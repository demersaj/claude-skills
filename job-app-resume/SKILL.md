---
name: job-app-resume
description: Takes a resume and job description, runs a 4-step analysis and optimization workflow, and produces an ATS-optimized resume saved as PDF. Use when the user wants to tailor their resume for a job, optimize for applicant tracking systems, or prepare for interviews.
argument-hint: [resume-file-or-path] [job-description-file-or-path]
---

# Job Application Resume Optimizer

Tailors a resume to a job description through a 4-step workflow, then outputs an updated PDF resume.

## Prerequisites

- User provides: **resume** (file path or pasted text) and **job description** (file path or pasted text)
- If files: read contents before starting. Support `.txt`, `.md`, `.pdf` (extract text first)
- **PDF output**: Install dependencies: `pip install -r ~/.claude/skills/job-app-resume/requirements.txt`

## Workflow

Run these four steps **in sequence**. Each step builds on the previous. Preserve outputs between steps.

### Step 1: Recruiter Match Analysis

**Prompt to run:**

> Act as a senior recruiter. Compare my resume to this job description. Give me a match score out of 100 and list my top 5 missing keywords.

**Input:** User's resume + job description  
**Output:** Match score (0–100), list of 5 missing keywords. Save these keywords for Step 2.

---

### Step 2: Rewrite Experience Section

**Prompt to run:**

> Rewrite my experience section to naturally include those keywords. Use the Google X-Y-Z formula: "Accomplished X, as measured by Y, by doing Z." Use at most 3–4 bullet points per role. Prioritize the most impactful, keyword-rich achievements.

**Input:** User's resume + the 5 keywords from Step 1  
**Output:** Full updated resume with rewritten experience section. This becomes the **updated resume** used in Steps 3–4 and for the final PDF.

---

### Step 3: ATS Filter Scan

**Prompt to run:**

> Now act as an application tracking system filter. Scan my updated resume and tell me which sections a bot would struggle to read.

**Input:** The updated resume from Step 2  
**Output:** List of sections/elements that would cause ATS parsing issues (e.g., tables, columns, graphics, unusual formatting). Optionally suggest fixes; apply fixes to the updated resume if the user wants before PDF export.

---

### Step 4: Hiring Manager Technical Q&A

**Prompt to run:**

> Act as the hiring manager for this role. Ask me the three hardest technical questions. Then write the best answer for each one based on my background.

**Input:** The updated resume from Step 2 + job description  
**Output:** Three technical questions + best answers tailored to the candidate's experience. Save as a separate document (e.g., `interview-prep.md`) for the user.

---

## Final Output: PDF Resume

1. Take the **updated resume** from Step 2 (with any ATS fixes from Step 3 if applied).
2. Ensure it is in clean Markdown or plain text format.
3. **Extract the company name from the job description**—read the job description and identify the hiring company (e.g., "Acme Corp", "Google", "Stripe"). This name is required for the PDF.
4. Run the PDF generation script (uses fixed font size—do NOT reduce font to fit). The script appends the company name to the filename automatically:

```bash
python ~/.claude/skills/job-app-resume/scripts/resume_to_pdf.py "path/to/updated_resume.md" -c "Company Name"
```

Output filename: `Andrew Demers Resume <company-name>.pdf` (e.g., `Andrew Demers Resume Acme_Corp.pdf`). The `-o` flag is optional; omit it to use the auto-generated filename.

5. **If the PDF is multi-page:** Reduce bullet points in the experience section until it fits on one page:
   - Remove the **least relevant** bullet points first (those with fewest keywords from Step 1).
   - Aim for 2–3 bullets per role for recent jobs; 1–2 for older roles.
   - Save the trimmed resume and re-run the script. Repeat until the output is one page.
6. Confirm the PDF was created and provide the file path to the user.

**Output format:** Always a **one-page PDF** with title and filename: `Andrew Demers Resume <company-name>`. Achieve one page by **reducing bullet points**, never by shrinking font size.

## Output Summary

Deliver to the user:

| Deliverable | Location |
|-------------|----------|
| Updated resume (PDF) | `Andrew Demers Resume <CompanyName>.pdf` |
| Match analysis | From Step 1 (score + keywords) |
| ATS issues & fixes | From Step 3 |
| Interview Q&A | `interview-prep.md` or equivalent |

## Notes

- If the resume is a PDF, extract text first (e.g., `pdftotext`, `pypdf`, or `pdfplumber`).
- For PDF extraction: `pip install pypdf` then use `pypdf.PdfReader` to extract text.
- If the user only wants specific steps, run those steps and skip the rest.
- The `-c` / `--company` flag is **required**—always extract the company name from the job description (look in the header, "About [Company]", or opening paragraph).
- The PDF script prints page count (e.g., "Created: X.pdf (2 pages)") and exits with code 1 if multi-page—trim bullets and retry.
