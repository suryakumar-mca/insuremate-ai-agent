# InsureMate – AI-Powered Insurance Customer Support Agent

InsureMate is an AI-powered insurance customer support agent designed to help customers access policy information, generate insurance quotations, understand claim documentation requirements, and submit plan-change requests through a conversational interface.

The project demonstrates how an AI agent can interact with backend APIs and a database through tool/function calling.

**Live Demo:** https://insuremate-ai-agent.onrender.com

**GitHub Repository:** https://github.com/suryakumar-mca/insuremate-ai-agent

---

## Features

- **Policy Lookup:** Retrieve policy details, coverage, premium, status, and expiry information.
- **Insurance Quotations:** Generate estimated insurance quotations based on customer details and requested coverage.
- **Claims Assistance:** Retrieve the required documents for different insurance claim types.
- **Plan Change Requests:** Submit plan-change requests for review and approval.
- **Conversational Memory:** Maintain conversation context across follow-up questions using session IDs.
- **Agent Activity Tracking:** Display tool execution activity so users can see how the agent interacts with backend services.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Integration | OpenRouter API |
| Agent Tool Calling | OpenAI-compatible function calling |
| Database | MongoDB Atlas |
| Frontend | HTML, Tailwind CSS, JavaScript |
| Markdown Rendering | Marked.js, DOMPurify |
| Deployment | Render |
| Version Control | Git, GitHub |

## Architecture

```text
User
 |
 v
Frontend (HTML, Tailwind CSS, JavaScript)
 |
 v
FastAPI Backend
 |
 v
AI Agent (OpenRouter)
 |
 |---- Tool: Policy Lookup
 |---- Tool: Generate Quotation
 |---- Tool: Claims Documents
 |---- Tool: Submit Plan Change Request
 |
 v
Backend Services
 |
 v
MongoDB Atlas
```

## Sample Policy numbers to interact with application

Policy numbers : POL10025, POL10026, POL10027

## Application Screenshots

### Welcome Screen
![InsureMate Welcome Screen](frontend/screenshots/landing-screen.png)

### Policy Details and Agent Tool Execution
![Policy Details](frontend/screenshots/policy-details.png)

### Plan Change Request and Approval Workflow
![Plan Change Request](frontend/screenshots/plan-change-request.png)