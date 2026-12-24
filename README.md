<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=220&color=0:0F172A,100:38BDF8&text=Vivaan%20Garg&fontAlignY=38&fontSize=46&fontColor=ffffff&animation=fadeIn" alt="Vivaan Garg" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=600&lines=Full-Stack+Developer;AI+Enthusiast;Problem+Solver;I+build+things+for+the+web" alt="Full-Stack Developer, AI Enthusiast, Problem Solver" />

I build useful web products, dependable backends, and AI-powered experiences.

[![Portfolio](https://img.shields.io/badge/Portfolio-0F172A?style=for-the-badge&logo=vercel&logoColor=white)](https://vivaangarg.vercel.app)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/vivaangarg2005)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/vivaangarg2005)
[![LeetCode](https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=white)](https://leetcode.com/u/vivaan2005/)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:vivaangarg2005@gmail.com)

<img src="https://komarev.com/ghpvc/?username=vivaangarg2005&style=flat-square&color=38BDF8&label=PROFILE+VIEWS" alt="Profile views" />

**[🚀 Projects](#-featured-projects)** &nbsp;•&nbsp; **[🧰 Stack](#-tech-stack)** &nbsp;•&nbsp; **[🏆 Wins](#-achievements)** &nbsp;•&nbsp; **[🤝 Connect](#-lets-connect)**

</div>

---

## 👋 About Me

```ts
const vivaan = {
  role: "Full-Stack Developer",
  education: "B.Tech IT @ GTBIT (GGSIPU)",
  location: "Delhi, India",
  cgpa: "9.05/10",
  leetcodeContestRating: 1716,
  focus: ["Full-stack engineering", "Backend development", "System design"],
  exploring: "Practical applications of AI",
};
```

## 🧰 Tech Stack

<div align="center">

**Languages**

<img src="https://skillicons.dev/icons?i=c,cpp,python,js,ts,mysql" alt="C, C++, Python, JavaScript, TypeScript, SQL" />

**Frontend**

<img src="https://skillicons.dev/icons?i=react,nextjs,html,css,tailwind,vite" alt="React, Next.js, HTML5, CSS3, Tailwind CSS, Vite" />

**Backend, Databases & Tools**

<img src="https://skillicons.dev/icons?i=nodejs,express,mongodb,mysql,git,github,postman" alt="Node.js, Express.js, MongoDB, MySQL, Git, GitHub, Postman" />

![Google Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)

</div>

**Core concepts:** `DSA` `OOP` `Operating Systems` `DBMS` `Computer Networks` `REST APIs` `JWT` `HttpOnly Cookies`

---

## 🚀 Featured Projects

### 🔥 TraceFlow — Behavioral Analytics & Spatial Intelligence

<div align="center">
  <a href="https://trace-flow-self.vercel.app/"><img src="./TraceFlow.png" alt="TraceFlow project preview" width="92%" /></a>
</div>

**React 19 · Vite · Node.js · Express · MongoDB Atlas · Vanilla JavaScript SDK**

An open-source analytics platform inspired by tools like Hotjar and Microsoft Clarity. It captures visitor interactions, reconstructs user journeys, and turns clicks into heatmaps over webpage previews.

```mermaid
flowchart LR
    A[🖱️ Visitor] --> B[tracker.js<br/>sanitizes + batches]
    B -->|sendBeacon / fetch| C[Express API<br/>Render]
    C --> D[(MongoDB Atlas)]
    D --> E[📊 Dashboard<br/>heatmaps + journeys]
```

<details>
<summary><b>✨ See what's under the hood</b></summary>

- **Lightweight tracking SDK:** A zero-dependency `tracker.js` script under 4 KB minified, designed to capture page views and clicks with minimal integration.
- **Responsive spatial analytics:** Stores pixel coordinates and viewport-relative percentages so interaction hotspots can be interpreted across screen sizes.
- **Privacy-aware collection:** Sanitizes sensitive text and likely PII on the client before events are sent to the API.
- **Reliable event delivery:** Batches events and uses `navigator.sendBeacon()` with a `fetch` keepalive fallback for navigation-sensitive interactions.
- **Session journeys:** Reconstructs chronological visitor timelines with page transitions, click targets, and relative event times.
- **Three heatmap views:** Thermal glow, a 10×10 density grid, and interactive pins, with desktop, tablet, and mobile viewport presets.
- **Two dashboard modes:** Store Owner summaries for business insights and Technical views for event telemetry and debugging.
- **Testing & deployment:** Reports 13/13 passing API integration tests; frontend and storefront on Vercel, ingestion API on Render, and data stored in MongoDB Atlas.

</details>

[![Live Demo](https://img.shields.io/badge/Live_Demo-16A34A?style=for-the-badge&logo=vercel&logoColor=white)](https://trace-flow-self.vercel.app/)

---

### 🛍️ The Anvor — Full-Stack E-Commerce Platform

<div align="center">
  <a href="https://the-anvor.vercel.app/"><img src="./The-Anvor.png" alt="The Anvor project preview" width="92%" /></a>
</div>

**Next.js · TypeScript · Node.js · Express.js · MongoDB**

A full-stack shopping platform with product discovery, secure authentication, and a persistent cart.

<details>
<summary><b>✨ See what's under the hood</b></summary>

- Product browsing with filtering, pagination, and dedicated product detail pages.
- Password- and OTP-based authentication using HttpOnly JWT cookies.
- Guest cart support with automatic merging into persistent MongoDB carts after sign-in.
- Atomic cart updates designed to maintain consistency during concurrent operations.

</details>

[![Live Demo](https://img.shields.io/badge/Live_Demo-16A34A?style=for-the-badge&logo=vercel&logoColor=white)](https://the-anvor.vercel.app/)

---

### 🤖 AI Resume Analyzer

<div align="center">
  <a href="https://resume-analyzer-vg.vercel.app/"><img src="./RA.png" alt="AI Resume Analyzer project preview" width="92%" /></a>
</div>

**React · Tailwind CSS · Node.js · Express.js · Google Gemini API**

An AI-powered tool that analyzes PDF resumes and generates structured, role-aware feedback.

<details>
<summary><b>✨ See what's under the hood</b></summary>

- Identifies strengths, improvement areas, and personalized skill recommendations.
- Uses Google Gemini for contextual resume analysis and actionable suggestions.
- Processes PDFs in memory with Multer Memory Storage.
- Uses IP-based rate limiting to help protect the API from abuse.

</details>

[![Live Demo](https://img.shields.io/badge/Live_Demo-16A34A?style=for-the-badge&logo=vercel&logoColor=white)](https://resume-analyzer-vg.vercel.app/)

---

## 🏆 Achievements

<div align="center">

| 🥇 Debug Run | 🏅 QubitX | 🏅 MatheThon | 🏅 Nexathon |
|:---:|:---:|:---:|:---:|
| **1st Prize** | **Top 10** finalist | Hackathon **finalist** | **Top 15** of 150 teams |

<a href="https://leetcode.com/u/vivaan2005/">
  <img src="https://leetcard.jacoblin.cool/vivaan2005?theme=nord&font=Fira%20Code&ext=contest" alt="LeetCode statistics" />
</a>

</div>

## 📈 GitHub Analytics

<div align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=vivaangarg2005&show_icons=true&theme=tokyonight&hide_border=true&rank_icon=github" alt="GitHub statistics" />
  <img height="165" src="https://streak-stats.demolab.com?user=vivaangarg2005&theme=tokyonight&hide_border=true" alt="GitHub contribution streak" />
</div>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=vivaangarg2005&theme=tokyo-night&hide_border=true" alt="GitHub activity graph" width="100%" />

---

## 🤝 Let's Connect

<div align="center">

I'm always happy to talk full-stack development, backend engineering, AI projects, and hackathons.

[![Portfolio](https://img.shields.io/badge/Portfolio-0F172A?style=for-the-badge&logo=vercel&logoColor=white)](https://vivaangarg.netlify.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/vivaangarg2005)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:vivaangarg2005@gmail.com)

*Thanks for visiting — let's build something useful.*

<img src="https://capsule-render.vercel.app/api?type=waving&height=100&section=footer&color=0:38BDF8,100:0F172A" alt="" width="100%" />

</div>
