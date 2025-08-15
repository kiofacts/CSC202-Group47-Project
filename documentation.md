Educational Game Score Analyzer - Documentation
==================================================

📌 Project Overview:
--------------------
This command-line application analyzes performance data from educational games.
It helps educators or game designers understand player progress, skill development,
engagement patterns, and recommend difficulty adjustments.

🎯 Project Goals:
--------------------
- Promote adaptive learning through data-driven feedback
- Monitor skill mastery across learning topics
- Identify top performers and areas needing improvement
- Export performance reports

📦 Requirements Specification:
-------------------------------
- Python 3.7+
- Standard Library only (no external packages required)
- Folders:
  - data_files/ → for CSV/JSON input files
  - reports/ → for auto-generated reports
  - models/, utils/, analytics/ → internal logic organization

🧑‍💻 How to Use (User Guide):
-------------------------------
1. Run `run_analyzer.py`
2. Select options from the menu:
   - Load game data (CSV or JSON)
   - Analyze scores, skills, and engagement
   - View difficulty recommendations
   - Generate performance report
3. Sample input files are provided in the `data_files/` folder.

🧪 Sample Files:
-----------------
- sample_sessions.csv
- sample_sessions.json

⚙️ Technical Documentation:
----------------------------
- models/: Player and GameSession classes
- analytics/: Modules for score, skill, engagement,difficulty analysis
- utils/: File I/O and validation
- reports/: Performance report generator
- main.py:CLI controller
- run_analyzer.py: External safe entry point - tests/: Unit tests for analyzer logi

📁 Folder Structure:
---------------------
project_root/
├── run_analyzer.py
├── main.py
├── models/
├── utils/
├── analytics/
├── reports/
├── data_files/
└── tests/

👨‍💻 Author: 
Oladepo Faruk Akolade
Jamiu Abdullah Ayinla
Farinto Stephen Oluwafemi
Obey Ebenezer Ayomide
Kajewole Israel Oladapo
