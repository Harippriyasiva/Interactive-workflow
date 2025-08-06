# ILMAH Interactive Workflow Guide
## International Lunar Mission for Advanced Habitability Research

### 🚀 Welcome to Your Paper Development Environment

This interactive workflow system provides everything you need to develop a high-quality ILMAH research paper with confidence and structure. The system is designed to guide you through the entire research and writing process, from initial literature review to final submission.

---

## 🔧 Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Workflow
```bash
python ilmah_workflow.py
```

### 3. Start Working
The workflow object will be available with all commands ready to use.

---

## 📋 Workflow Overview

### Phase 1: 🔍 Research Foundation
- **Organize literature sources** with relevance tracking
- **Build research database** with notes and status
- **Track key research areas** specific to ILMAH

### Phase 2: 📝 Content Development  
- **Structured paper outline** with word count targets
- **Technical specifications** for all systems
- **Assessment methodology** frameworks

### Phase 3: 📊 Data Analysis
- **Mission simulation data** generation and analysis
- **Interactive visualizations** for results
- **Statistical analysis** tools

### Phase 4: 🤝 Collaboration
- **Multi-author coordination** with assignments
- **Progress tracking** and deadlines
- **Version control** simulation

### Phase 5: ✅ Finalization
- **Citation management** with automatic formatting
- **Export capabilities** for all data
- **Submission checklist** and quality control

---

## 🎯 Key Features

### Research Organization
```python
# Add research sources with tracking
workflow.add_research_source(
    topic="Space Habitat Design",
    source="NASA Technical Report XYZ",
    relevance="High", 
    notes="Key design principles for lunar habitats"
)

# View organized research database
workflow.show_research_database()
```

### Paper Structure Management
```python
# View complete paper structure with word counts
workflow.show_structure()

# Track progress across all sections
workflow.show_dashboard()
```

### Technical Content Generation
```python
# Display technical specifications
workflow.show_technical_specs()

# Generate content for specific systems
workflow.generate_technical_section("Inflatable_Habitat")
workflow.generate_technical_section("Electrical_Rover")
workflow.generate_technical_section("NDX2AT_Suits")
```

### Data Analysis & Visualization
```python
# Generate sample mission data
workflow.generate_sample_data()

# Create comprehensive dashboard
workflow.create_mission_dashboard()
```

### Collaboration Management
```python
# Assign sections to authors
workflow.assign_section(
    author="Lead Researcher",
    section="Introduction", 
    contrib_type="Writing",
    deadline="2024-02-15"
)

# Track assignments
workflow.show_assignments()
```

### Citation & Export Tools
```python
# Format citations automatically
workflow.format_citation("vanbroock2015")

# Generate complete bibliography
workflow.generate_bibliography()

# Export all data
workflow.export_all_data()
```

---

## 📊 Paper Structure (5,850 words total)

### 1. Abstract (250 words)
- ILMAH mission objectives
- Integrated systems approach  
- Crew assessment methodologies
- Key findings and implications

### 2. Introduction (800 words)
- Lunar mission background
- Human factors challenges
- Analog research importance
- UND HSL contributions

### 3. Integrated Systems Description (1,200 words)
- **Inflatable Habitat (13m x 3m x 3m)**
  - 4-person crew capacity
  - Sleeping quarters, lab, kitchen, bathroom
  - Rigid frame + inflatable structure
  
- **Electrical Rover**
  - 2-person normal, 4-person emergency capacity
  - 360° viewing, communication systems
  - 8kg sample collection capacity
  
- **NDX-2AT Space Suits**
  - Mars surface operation design
  - Dust mitigation features
  - Rover integration via suit ports

### 4. Crew Assessment Methodology (1,000 words)
- **Sleep & Circadian Assessment**
  - Pittsburgh Sleep Quality Index
  - Epworth Sleepiness Scale
  - Actigraphy monitoring
  
- **Physiological Monitoring**
  - Temperature sensors (i-Buttons)
  - Heart rate variability
  - Biomarker analysis (cortisol, melatonin)
  
- **Performance Evaluation**
  - Psychomotor Vigilance Task (PVT)
  - Reaction time assessment
  - Cognitive performance tracking

### 5. Mission Simulation Results (1,500 words)
- 10-day mission outcomes
- System performance data
- Crew adaptation patterns
- Operational challenges and solutions

### 6. Discussion & Future Work (800 words)
- Implications for lunar missions
- System improvements needed
- Scaling considerations
- Research recommendations

### 7. Conclusion (300 words)
- Summary of achievements
- Contribution to field
- Next steps

---

## 🔬 Technical Systems Covered

### Inflatable Habitat (IH)
- **Dimensions**: 13m long × 3m wide × 3m high
- **Construction**: Inflatable structure with rigid internal frame
- **Benefits**: Lower mass, compact stowage, large volume
- **Areas**: 4 sleeping quarters, bathroom, kitchen/galley, laboratory

### Electrical Rover (ER)
- **Crew Capacity**: 2 normal operation, 4 emergency
- **Features**: Radio communication, 360° viewing cupola, night illumination
- **Sample Capacity**: 8 kg rocks/soil collection
- **Integration**: Suit ports, habitat tunnel connection

### NDX-2AT Space Suits
- **Design Basis**: NDX-2 lunar prototype adaptation
- **Configuration**: Two-piece planetary suits
- **Target Environment**: Martian surface operations
- **Key Features**: Mobility optimization, dust mitigation, rover integration

---

## 🧠 Assessment Methodologies

### Sleep & Circadian Monitoring
- **Pittsburgh Sleep Quality Index**: 18-question assessment (pathological >4 points)
- **Epworth Sleepiness Scale**: 8-question somnolence assessment (pathological >10 points)
- **Actigraphy**: Wrist-worn accelerometer, 10+ day continuous monitoring
- **Temperature Monitoring**: i-Button sensors, 10-minute intervals

### Performance Testing
- **Psychomotor Vigilance Task (PVT)**: Reaction time assessment
- **Cognitive Performance**: Alertness and attention measurement
- **Sleep Debt Correlation**: Performance decline tracking

### Biomarker Analysis
- **Melatonin**: Circadian phase position marker (peaks after midnight)
- **Cortisol**: Stress biomarker (peaks ~30 min after waking)
- **Sample Types**: Blood, saliva, urine collection options

---

## 📈 Sample Data Analysis

The workflow generates realistic mission simulation data including:

- **Sleep Quality Progression**: Individual crew member tracking
- **Sleep Duration Trends**: NASA minimum compliance (6.5+ hours)
- **System Performance**: Habitat pressure, rover battery, communication quality
- **Statistical Analysis**: Mean values, standard deviations, trend analysis

### Dashboard Visualizations
- Multi-panel mission dashboard
- Crew-specific performance tracking
- System health monitoring
- Threshold compliance indicators

---

## 🤝 Collaboration Features

### Author Assignment System
- Section-specific assignments
- Contribution type tracking (writing, analysis, review)
- Deadline management
- Progress status updates

### Version Control Simulation
- Change tracking
- Author attribution
- Timeline management
- Review coordination

---

## 📚 Built-in Citations

### Key References Included
- **Van Broock et al. (2015)**: Core UND integrated outpost research
- **Musilova et al. (2021)**: International MoonBase Alliance HI-SEAS studies
- Automatic APA formatting
- DOI and conference paper support

### Citation Management
- Add new sources easily
- Automatic formatting in multiple styles
- Complete bibliography generation
- Export capabilities

---

## 🎯 Getting Started Checklist

### Day 1: Setup & Familiarization
- [ ] Install requirements and run workflow
- [ ] Explore paper structure with `workflow.show_structure()`
- [ ] Review technical specifications with `workflow.show_technical_specs()`
- [ ] Add initial research sources

### Day 2-3: Research Foundation
- [ ] Build comprehensive research database
- [ ] Assign sections to team members
- [ ] Generate sample data for analysis
- [ ] Review assessment methodologies

### Week 1: Content Development
- [ ] Begin writing assigned sections
- [ ] Use technical content generators
- [ ] Create mission simulation analysis
- [ ] Track word count progress

### Week 2: Data Analysis & Visualization
- [ ] Analyze mission simulation results
- [ ] Create publication-quality figures
- [ ] Develop statistical summaries
- [ ] Integrate findings into results section

### Week 3-4: Integration & Review
- [ ] Combine all sections
- [ ] Format citations and bibliography
- [ ] Create submission package
- [ ] Final quality review

---

## 🔧 Advanced Commands

### Complete Command Reference
```python
# Research Management
workflow.help()                                    # Show all commands
workflow.add_research_source(topic, source, rel, notes)  # Add sources
workflow.show_research_database()                  # View database
workflow.export_research_database()                # Export to CSV

# Paper Development  
workflow.show_structure()                          # Paper outline
workflow.show_dashboard()                          # Progress overview
workflow.track_word_count()                        # Word count status

# Technical Content
workflow.show_technical_specs()                    # All system specs
workflow.generate_technical_section(system)        # System content
workflow.show_assessment_tools()                   # Assessment methods

# Data Analysis
workflow.generate_sample_data()                    # Create mission data
workflow.create_mission_dashboard()                # Visualization dashboard
workflow.analyze_sleep_data()                      # Sleep analysis
workflow.analyze_system_performance()              # System analysis

# Collaboration
workflow.assign_section(author, section, type, deadline)  # Assign work
workflow.show_assignments()                        # View assignments
workflow.update_progress(author, section, status)  # Update progress

# Export & Citations
workflow.format_citation(key, style)               # Format citations
workflow.generate_bibliography()                   # Complete bibliography
workflow.export_all_data()                         # Export everything
```

---

## 🚀 Success Tips

### 1. Start Early, Iterate Often
- Use the workflow from day one
- Update progress regularly
- Build incrementally

### 2. Leverage Automation
- Use built-in technical specifications
- Generate sample data for analysis
- Automate citation formatting

### 3. Collaborate Effectively
- Assign clear responsibilities
- Track deadlines and progress
- Use version control features

### 4. Focus on Quality
- Follow the structured approach
- Use assessment methodologies correctly
- Validate technical specifications

### 5. Plan for Submission
- Export data regularly
- Maintain bibliography throughout
- Use quality control checklists

---

## 🎉 Expected Outcomes

Using this workflow, you will produce:

- **High-quality ILMAH research paper** (~5,850 words)
- **Publication-ready figures** and visualizations
- **Comprehensive data analysis** of mission simulations
- **Professional bibliography** with proper citations
- **Collaborative documentation** of the research process

The workflow ensures your paper meets academic standards while providing the structure and confidence needed for successful publication in space research journals.

---

**Ready to launch your ILMAH research! 🌙🚀**

For additional help, run `workflow.help()` or contact the research team.