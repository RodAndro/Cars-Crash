# Research Paper Outline & Academic Report
## Architecture, Networking, and Usability in 2D Mobile Arcade Vehicular Combat

**Course:** ITSD 85 – Mobile Game Development  
**Project Title:** Crown Rush: Arena Showdown  

---

### Abstract
A brief 200–250 word summary outlining:
- Context of mobile arcade games with level progression and local networking.
- Problem statement: Balancing real-time physics responsiveness, lightweight local peer-to-peer multiplayer synchronization, and intuitive touch controls on resource-constrained Android mobile hardware.
- Methodology: Implementation in Godot Engine 4.7 using GDScript, ENet peer networking, and decomposed kinematics.
- Evaluation: Usability testing across single-player AI campaign progression and 2-device Wi-Fi multiplayer.
- Key outcomes and conclusions.

---

### 1. Introduction
1.1 Background of Mobile Arcade Vehicular Combat Games  
1.2 Industry Trends and Pedagogical Context (ITSD 85)  
1.3 Research Objectives and Engineering Goals  
1.4 Scope and Limitations  

---

### 2. Literature Review & Related Work
2.1 Evolution of Top-Down Vehicle Mechanics in Mobile Games  
2.2 Mobile Touch Interaction Paradigms (Virtual Joysticks vs Accelerometer vs Dual-Axis)  
2.3 Peer-to-Peer vs Client-Server Architectures in Local Mobile Multiplayer  
2.4 State Synchronization and Latency Mitigation in Wireless LAN Gaming  

---

### 3. System Architecture & Technical Implementation
3.1 Architectural Overview (Autoloads, Scenes, Actor Hierarchy)  
3.2 Kinematic Vehicle Physics & Arcade Drift Modeling (`CharacterBody2D`)  
3.3 Progressive Campaign AI State Machine (Wander, Crown Hunt, Combat Engagement) and Dual Campaign Objectives
3.4 Local Wi-Fi Multiplayer Protocol (`ENetMultiplayerPeer`, Remote Procedure Calls, Authority Management)  
3.5 Data Persistence Architecture (`ConfigFile` schema, atomic file writes)  
3.6 Procedural Audio Synthesis Engine (Algorithmic 16-bit PCM Audio Generation)  

---

### 4. Usability Study & Experimental Methodology
4.1 Participant Demographics and Device Matrix  
4.2 Evaluation Metrics (Task Completion Time, Error Rate, System Usability Scale / SUS)  
4.3 Experimental Setup: Offline Campaign Progression vs Online Wi-Fi Latency  
4.4 Playtest Observation Protocols and Qualitative Recording  

---

### 5. Results & Discussion
5.1 Level Progression, Dual Objectives, and Difficulty Curve Analysis (Levels 1 through 5)
5.2 Touch Controls Accuracy and Ergonomics Assessment  
5.3 Local Multiplayer Synchronization Fidelity and Packet Overhead  
5.4 Memory Footprint, Battery Drain, and Mobile Thermal Performance  

---

### 6. Challenges Encountered & Mitigation Strategies
6.1 Multiplayer Packet Ordering and Interpolation over Wi-Fi  
6.2 Android Orientation and Diverse Aspect Ratio Adaptation  
6.3 Balancing AI Aggression and Crown Collection Mechanics  

---

### 7. Conclusion & Future Work
7.1 Summary of Contributions  
7.2 Recommendations for Classroom Demonstrations  
7.3 Future Enhancements (Online Global Matchmaking, Bluetooth Peer Discovery, Vehicle Customization)  

---

### References
- Godot Engine Documentation (v4.7). High-Level Multiplayer & GDScript Reference.
- ISO 9241-11: Usability Metrics and Ergonomics of Human-System Interaction.
- Related Academic Publications on Mobile Peer-to-Peer Game Networking.
