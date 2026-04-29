# 🔐 MCP-Orchestrated Agentic AI Cyber Security System

## 📌 Overview
This project presents an MCP-Orchestrated Agentic AI-based cybersecurity system that automates threat detection, alert generation, and digital forensics using a multi-agent architecture.

The system uses multiple intelligent agents that collaborate to monitor logs, analyze threats, generate alerts, and produce forensic reports.

---

## 🚀 Features
- 📥 Log Collection using Collector Agent
- 🧠 Threat Detection using Analyzer Agent
- 🚨 Real-time Alert Generation
- 🕵️ Automated Forensic PDF Report Generation
- 🔄 MCP-based Orchestration
- 🌐 Web Dashboard for Monitoring
- ⚙️ Microservices Architecture using FastAPI

---

## 🏗️ Architecture
The system is built using multiple agents:

- Log Server → Provides logs
- Collector Agent → Fetches logs
- Analyzer Agent → Detects threats
- Alert Agent → Generates alerts
- Forensics Agent → Creates PDF reports
- MCP Orchestrator → Controls workflow

---

## 🛠️ Tech Stack
- Python
- FastAPI
- Uvicorn
- Requests
- ReportLab (PDF generation)

---

## ▶️ How to Run

```bash
cd MCP_Agentic_CyberAI
venv\Scripts\activate
start_all.bat