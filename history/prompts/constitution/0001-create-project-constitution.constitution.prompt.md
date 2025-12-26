---
id: 1
title: "Create Project Constitution"
stage: constitution
date: "2025-12-25"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "main"
user: "Fatima"
command: "/sp.constitution"
labels: ["constitution", "project-setup", "principles", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - ".specify/memory/constitution.md"
tests: []
---

# Create Project Constitution

## Prompt Text
```
AI-Native Textbook for Physical AI & Humanoid Robotics

Project: Build a fully AI-native, interactive, intelligent textbook that teaches the complete Physical AI and Humanoid Robotics domain as a full educational book. The book must consist of exactly 4 comprehensive, detailed chapters based on the provided modules. The full, original, and complete text for all 4 chapters must be generated as part of the deliverables. The product must be fast, simple, beautiful, and feel like a REAL AI-powered educator.

Core principles:
- Mission-driven: Deliver a complete, in-depth learning experience covering the entire Physical AI and Humanoid Robotics field through the 4 specified modules
- AI-native design: Leverage AI deeply for personalization, interaction, summaries, quizzes, and grounded responses across the full book
- Simplicity and speed: Clean UI, fast loading, mobile-friendly, minimal complexity while providing complete educational depth
- Accuracy and grounding: All chatbot answers must be strictly based on the complete book content via RAG
- Free-tier viability: Must fully work on free tiers of all services (Qdrant + Neon)

Key standards:
- Core deliverables:
  1. Docusaurus-based interactive textbook with exactly 4 detailed, complete chapters (full original text generated):
     - Module 1: The Robotic Nervous System (ROS 2) – Focus: Middleware for robot control, ROS 2 Nodes, Topics, Services, Bridging Python Agents to ROS controllers using rclpy, Understanding URDF for humanoids
     - Module 2: The Digital Twin (Gazebo & Unity) – Focus: Physics simulation and environment building, Simulating physics/gravity/collisions in Gazebo, High-fidelity rendering and HRI in Unity, Simulating sensors (LiDAR, mmaries per chapter generated
- Fully deployed URLs live and stable
- 90-second demo recorded

Risks & Mitigation:
- RAG low accuracy → use chunking + MiniLM embeddings
- Token usage high → implement in phases
- User confusion → keep UI minimal and clean
- Backend errors → add health checks + logging

User Stories (Prioritized):
1. As a learner, I want to read the complete textbook smoothly
2. As a learner, I want to ask the chatbot questions (grounded in full book)
3. As a learner, I want personalized content based on my background
4. As a learner, I want Urdu translation
5. As a learner, I wDepth Cameras, IMUs)
     - Module 3: The AI-Robot Brain (NVIDIA Isaac™) – Focus: Advanced perception and training, NVIDIA Isaac Sim for photorealistic simulation and synthetic data, Isaac ROS for hardware-accelerated VSLAM and navigation, Nav2 for bipedal humanoid path planning
     - Module 4: Vision-Language-Action (VLA) – Focus: Convergence of LLMs and Robotics, Voice-to-Action using OpenAI Whisper, Cognitive Planning with LLMs to translate natural language into ROS 2 actions, Capstone Project: Autonomous Humanoid (voice command → path planning → navigation → object identification → manipulation)
  2. Fully functional RAG chatbot answering questions ONLY from the complete book content
  3. User authentication (signup/login) using Better-Auth
  4. Personalized chapter content based on user background
  5. One-click Urdu translation for every chapter
  6. Auto-generated summaries, quizzes, and learning boosters per chapter
- Each chapter must contain full, original, detailed educational text (not outlines) suitable for RAG grounding
- Total book reading time < 45 minutes
- Architecture:
  - Frontend: Vercel
  - Backend: Railway
  - Vectors: Qdrant
  - Database: Neon
  - Clean folder structure: /backend, /website, /rag, /agents
- Use reusable agent skills for bonus scoring

Constraints:
- Must work entirely on free tiers (Qdrant + Neon)
- Must deploy within 90 seconds demo recording
- Must support low-end devices (users reading on phones)
- Must avoid complexity and heavy dependencies
- No extra animations beyond minimal useful motion
- No overly long individual chapters (keep each concise yet complete and detailed)
- No complex robotics code – only educational content and explanations

Success criteria:
- Clean UI, fast loading, mobile-friendly
- Complete 4-chapter book fully written and readable in < 45 minutes total
- RAG answers accurate, cited, and grounded in the complete book
- Personalization visibly improves text
- Urdu translation high-quality and fast
- Fully deployed with live, stableant summaries + quizzes
6. As an admin, I want clean architecture and deployment

Non-Goals:
- No extra animations beyond minimal useful motion
- No complex robotics code – only educational content
- No additional chapters beyond the specified 4 modules

Architecture Principles:
- Keep frontend extremely simple, readable
- Keep backend modular (FastAPI + services + routes)
- All data must be stored cleanly in Neon + Qdrant
- Use clean folder structure: /backend, /website, /rag, /agents
- Use reusable agent skills for bonus scoring
```

## Response Text
Updated the project constitution file (.specify/memory/constitution.md) with project-specific principles and governance for the AI-Native Textbook for Physical AI & Humanoid Robotics project, including 6 core principles and compliance requirements.

## Outcome Impact
Created a comprehensive project constitution that establishes the foundational principles, deliverables, constraints, and governance for the AI-Native Textbook project. The constitution now reflects the specific requirements for building an interactive, AI-powered educational platform focused on Physical AI and Humanoid Robotics.

## Tests Summary
None

## Files Summary
- .specify/memory/constitution.md: Updated with project-specific principles and governance

## Next Prompts
- "/sp.specify" to create the feature specification based on these principles
- "/sp.plan" to develop the implementation plan

## Reflection Note
The constitution update successfully captured all key project requirements including mission-driven education, AI-native design, simplicity and speed, free-tier viability, accuracy and grounding, and modularity principles.

## Failure Modes Observed
None

## Next Experiment to Improve Prompt Quality
N/A