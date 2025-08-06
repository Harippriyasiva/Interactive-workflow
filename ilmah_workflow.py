#!/usr/bin/env python3
"""
ILMAH Paper Interactive Workflow
International Lunar Mission for Advanced Habitability Research

This script provides a complete workflow for developing your ILMAH research paper
with confidence and structure.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os
from pathlib import Path

# Set up plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class ILMAHWorkflow:
    """Interactive workflow manager for ILMAH paper development"""
    
    def __init__(self):
        self.research_data = {
            'topic': [],
            'source': [],
            'relevance': [],
            'notes': [],
            'date_added': [],
            'status': []
        }
        
        self.paper_structure = {
            '1. Abstract': {
                'word_count': 250,
                'status': 'planning',
                'key_points': [
                    'ILMAH mission objectives',
                    'Integrated systems approach',
                    'Crew assessment methodologies',
                    'Key findings and implications'
                ]
            },
            '2. Introduction': {
                'word_count': 800,
                'status': 'planning',
                'key_points': [
                    'Lunar mission background',
                    'Human factors challenges',
                    'Analog research importance',
                    'UND HSL contributions'
                ]
            },
            '3. Integrated Systems Description': {
                'word_count': 1200,
                'status': 'planning',
                'key_points': [
                    'Inflatable Habitat design',
                    'Electrical Rover specifications',
                    'NDX-2AT space suits',
                    'Airlock and tunnel systems'
                ]
            },
            '4. Crew Assessment Methodology': {
                'word_count': 1000,
                'status': 'planning',
                'key_points': [
                    'Psychophysiological monitoring',
                    'Sleep and circadian assessment',
                    'Performance evaluation tools',
                    'Stress and workload measures'
                ]
            },
            '5. Mission Simulation Results': {
                'word_count': 1500,
                'status': 'planning',
                'key_points': [
                    '10-day mission outcomes',
                    'System performance data',
                    'Crew adaptation patterns',
                    'Operational challenges'
                ]
            },
            '6. Discussion & Future Work': {
                'word_count': 800,
                'status': 'planning',
                'key_points': [
                    'Implications for lunar missions',
                    'System improvements needed',
                    'Scaling considerations',
                    'Research recommendations'
                ]
            },
            '7. Conclusion': {
                'word_count': 300,
                'status': 'planning',
                'key_points': [
                    'Summary of achievements',
                    'Contribution to field',
                    'Next steps'
                ]
            }
        }
        
        self.technical_specs = {
            'Inflatable_Habitat': {
                'dimensions': '13m x 3m x 3m',
                'crew_capacity': 4,
                'areas': ['4 sleeping quarters', 'bathroom', 'kitchen/galley', 'laboratory'],
                'construction': 'Inflatable structure with rigid internal frame',
                'benefits': ['Lower mass', 'Compact stowage', 'Large internal volume']
            },
            'Electrical_Rover': {
                'crew_capacity': '2 normal, 4 emergency',
                'features': ['Radio communication', '360° viewing cupola', 'Night illumination'],
                'sample_capacity': '8 kg rocks/soil',
                'construction': 'Fiberglass/epoxy composite shell',
                'integration': 'Suit ports, habitat tunnel connection'
            },
            'NDX2AT_Suits': {
                'design_basis': 'NDX-2 lunar prototype',
                'configuration': 'Two-piece planetary suits',
                'target_env': 'Martian surface operations',
                'features': ['Mobility optimization', 'Dust mitigation', 'Rover integration'],
                'connection': 'Suit ports on electrical rover'
            }
        }
        
        self.assessment_tools = {
            'Questionnaires': {
                'Epworth_Sleepiness_Scale': {
                    'purpose': 'Assess excessive somnolence',
                    'questions': 8,
                    'max_score': 24,
                    'pathological_threshold': '>10 points'
                },
                'Pittsburgh_Sleep_Quality_Index': {
                    'purpose': 'Evaluate sleep quality',
                    'questions': 18,
                    'max_score': 21,
                    'pathological_threshold': '>4 points'
                }
            },
            'Physiological_Monitoring': {
                'Actigraphy': {
                    'method': 'Wrist-worn accelerometer',
                    'measures': 'Rest/activity cycles',
                    'resolution': '0.1G',
                    'duration': '10+ days continuous'
                },
                'Temperature_Monitoring': {
                    'method': 'i-Button wrist sensors',
                    'measures': 'Circadian rhythm parameters',
                    'frequency': 'Every 10 minutes',
                    'duration': '5 days typical'
                }
            }
        }
        
        self.collaboration_data = {
            'author': [],
            'section': [],
            'contribution_type': [],
            'status': [],
            'deadline': [],
            'notes': []
        }
        
        self.citations = {
            'vanbroock2015': {
                'authors': 'Van Broock, L., de León, P., & Vigo, D. E.',
                'year': 2015,
                'title': 'Integrated Planetary Outpost Simulation to Assess Crew Psychophysiological Response as a First Approach to a Lunar/Mars Manned Base Settlement',
                'journal': 'American Journal of Medical and Biological Research',
                'volume': 3,
                'issue': 4,
                'pages': '107-112',
                'doi': '10.12691/ajmbr-3-4-5'
            },
            'musilova2021': {
                'authors': 'Musilova, M., Foing, B. H., & Rogers, H.',
                'year': 2021,
                'title': 'International Moonbase Alliance campaigns at HI-SEAS - Preparing for Future Moon & Mars Human Exploration',
                'conference': '43rd COSPAR Scientific Assembly',
                'location': 'Virtual Event'
            }
        }
        
        # Initialize sample data
        self._initialize_sample_data()
    
    def _initialize_sample_data(self):
        """Initialize the workflow with sample research data"""
        self.add_research_source(
            'Integrated Planetary Outpost',
            'Van Broock et al. (2015) - Integrated Planetary Outpost Simulation',
            'High',
            'Core UND research on habitat integration, crew assessment, sleep studies'
        )
        
        self.add_research_source(
            'Space Analog Missions',
            'International MoonBase Alliance - HI-SEAS Studies',
            'High',
            'Analog mission protocols, crew selection, operational procedures'
        )
    
    def welcome(self):
        """Display welcome message and workflow overview"""
        print("🚀 ILMAH Paper Interactive Workflow")
        print("=" * 50)
        print("International Lunar Mission for Advanced Habitability Research")
        print("\nThis workflow provides a complete system for developing your")
        print("ILMAH research paper with confidence and structure.\n")
        
        print("📋 Workflow Phases:")
        phases = [
            ("🔍 Research Setup", "Literature review, source organization"),
            ("📝 Content Development", "Technical sections, methodology"),
            ("📊 Data Analysis", "Visualization, results processing"),
            ("🤝 Collaboration", "Multi-author coordination"),
            ("✅ Finalization", "Integration, formatting, submission")
        ]
        
        for phase, description in phases:
            print(f"  {phase}: {description}")
        
        print("\n🎯 Quick Start Commands:")
        print("  workflow.show_structure()     - View paper structure")
        print("  workflow.add_research_source() - Add research sources")
        print("  workflow.generate_sample_data() - Create sample data")
        print("  workflow.show_dashboard()     - View progress dashboard")
        print("  workflow.help()               - Show all commands")
    
    def help(self):
        """Display all available commands"""
        print("🔧 ILMAH Workflow Commands")
        print("=" * 40)
        
        commands = {
            "Research Management": [
                "add_research_source(topic, source, relevance, notes)",
                "show_research_database()",
                "export_research_database()"
            ],
            "Paper Structure": [
                "show_structure()",
                "update_section_status(section, status)",
                "track_word_count()",
                "show_progress()"
            ],
            "Technical Content": [
                "show_technical_specs()",
                "generate_technical_section(system)",
                "show_assessment_tools()"
            ],
            "Data Analysis": [
                "generate_sample_data()",
                "create_mission_dashboard()",
                "analyze_sleep_data()",
                "analyze_system_performance()"
            ],
            "Collaboration": [
                "assign_section(author, section, type, deadline)",
                "show_assignments()",
                "update_progress(author, section, status)"
            ],
            "Citations & Export": [
                "format_citation(key, style='apa')",
                "generate_bibliography()",
                "export_all_data()"
            ]
        }
        
        for category, cmd_list in commands.items():
            print(f"\n📁 {category}:")
            for cmd in cmd_list:
                print(f"  • {cmd}")
    
    def add_research_source(self, topic, source, relevance, notes, status='pending'):
        """Add a research source to tracking system"""
        self.research_data['topic'].append(topic)
        self.research_data['source'].append(source)
        self.research_data['relevance'].append(relevance)
        self.research_data['notes'].append(notes)
        self.research_data['date_added'].append(datetime.now().strftime('%Y-%m-%d'))
        self.research_data['status'].append(status)
        
        print(f"✅ Added research source: {source}")
        return pd.DataFrame(self.research_data)
    
    def show_research_database(self):
        """Display current research database"""
        if not self.research_data['topic']:
            print("❌ No research sources added yet")
            return None
        
        df = pd.DataFrame(self.research_data)
        print("📚 Research Database:")
        print(df.to_string(index=False))
        return df
    
    def show_structure(self):
        """Display paper structure with word counts and status"""
        total_words = sum([section['word_count'] for section in self.paper_structure.values()])
        print(f"📄 ILMAH Paper Structure (Target: {total_words} words)")
        print("=" * 60)
        
        for section, details in self.paper_structure.items():
            status_emoji = {
                'planning': '⏳',
                'in_progress': '🔄',
                'review': '👀',
                'completed': '✅'
            }.get(details['status'], '❓')
            
            print(f"\n{status_emoji} {section} ({details['word_count']} words)")
            print(f"   Status: {details['status']}")
            print("   Key Points:")
            for point in details['key_points']:
                print(f"   • {point}")
    
    def show_technical_specs(self):
        """Display technical specifications for all systems"""
        print("🔬 Technical Specifications")
        print("=" * 40)
        
        for system, specs in self.technical_specs.items():
            print(f"\n🔧 {system.replace('_', ' ')}")
            for key, value in specs.items():
                if isinstance(value, list):
                    print(f"  {key.title()}:")
                    for item in value:
                        print(f"    • {item}")
                else:
                    print(f"  {key.title()}: {value}")
    
    def generate_technical_section(self, system_name):
        """Generate technical content for a specific system"""
        if system_name not in self.technical_specs:
            available = ', '.join(self.technical_specs.keys())
            print(f"❌ System not found. Available: {available}")
            return
        
        specs = self.technical_specs[system_name]
        print(f"\n📋 {system_name.replace('_', ' ')} Technical Section")
        print("-" * 50)
        
        for key, value in specs.items():
            if isinstance(value, list):
                print(f"\n**{key.title()}:**")
                for item in value:
                    print(f"- {item}")
            else:
                print(f"\n**{key.title()}:** {value}")
    
    def show_assessment_tools(self):
        """Display crew assessment methodology tools"""
        print("🧠 Crew Assessment Tools")
        print("=" * 30)
        
        for category, tools in self.assessment_tools.items():
            print(f"\n📊 {category.replace('_', ' ')}")
            for tool_name, details in tools.items():
                print(f"\n  🔹 {tool_name.replace('_', ' ')}")
                for key, value in details.items():
                    print(f"    {key.title()}: {value}")
    
    def generate_sample_data(self):
        """Generate sample mission data for analysis"""
        np.random.seed(42)
        
        mission_days = 10
        crew_size = 3
        
        # Sleep quality data
        self.sleep_data = {
            'day': list(range(1, mission_days + 1)) * crew_size,
            'crew_member': [f'Crew_{i+1}' for i in range(crew_size) for _ in range(mission_days)],
            'sleep_quality_score': np.random.normal(3.5, 1.2, mission_days * crew_size).clip(0, 21),
            'sleep_duration': np.random.normal(7.2, 0.8, mission_days * crew_size).clip(4, 10)
        }
        
        # System performance data
        self.system_data = {
            'day': list(range(1, mission_days + 1)),
            'habitat_pressure': np.random.normal(14.7, 0.2, mission_days),
            'rover_battery_level': 100 - np.cumsum(np.random.exponential(2, mission_days)),
            'communication_quality': np.random.uniform(85, 98, mission_days)
        }
        
        print("📊 Sample mission data generated successfully!")
        print(f"   • Sleep data for {crew_size} crew members over {mission_days} days")
        print(f"   • System performance metrics")
        print("\nUse create_mission_dashboard() to visualize the data")
    
    def create_mission_dashboard(self):
        """Create comprehensive mission data visualization"""
        if not hasattr(self, 'sleep_data'):
            print("❌ No data available. Run generate_sample_data() first.")
            return
        
        sleep_df = pd.DataFrame(self.sleep_data)
        system_df = pd.DataFrame(self.system_data)
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('ILMAH Mission Simulation Dashboard', fontsize=16, fontweight='bold')
        
        # Sleep Quality Trends
        ax1 = axes[0, 0]
        for crew in sleep_df['crew_member'].unique():
            crew_data = sleep_df[sleep_df['crew_member'] == crew]
            ax1.plot(crew_data['day'], crew_data['sleep_quality_score'], 
                    marker='o', label=crew, linewidth=2)
        ax1.axhline(y=4, color='red', linestyle='--', alpha=0.7, label='Pathological Threshold')
        ax1.set_xlabel('Mission Day')
        ax1.set_ylabel('Sleep Quality Score')
        ax1.set_title('Sleep Quality Progression')
        ax1.legend()
        ax1.grid(alpha=0.3)
        
        # Sleep Duration
        ax2 = axes[0, 1]
        sleep_avg = sleep_df.groupby('day')['sleep_duration'].mean()
        sleep_std = sleep_df.groupby('day')['sleep_duration'].std()
        ax2.errorbar(sleep_avg.index, sleep_avg.values, yerr=sleep_std.values, 
                    marker='s', capsize=5, capthick=2, linewidth=2)
        ax2.axhline(y=6.5, color='orange', linestyle='--', alpha=0.7, label='NASA Minimum')
        ax2.set_xlabel('Mission Day')
        ax2.set_ylabel('Sleep Duration (hours)')
        ax2.set_title('Average Sleep Duration ± SD')
        ax2.legend()
        ax2.grid(alpha=0.3)
        
        # Habitat Pressure
        ax3 = axes[1, 0]
        ax3.plot(system_df['day'], system_df['habitat_pressure'], 
                'b-', marker='o', linewidth=2)
        ax3.axhline(y=14.7, color='red', linestyle='--', alpha=0.7, label='Target Pressure')
        ax3.fill_between(system_df['day'], 14.5, 14.9, alpha=0.2, color='green', label='Safe Range')
        ax3.set_xlabel('Mission Day')
        ax3.set_ylabel('Pressure (psi)')
        ax3.set_title('Habitat Atmospheric Pressure')
        ax3.legend()
        ax3.grid(alpha=0.3)
        
        # Communication Quality
        ax4 = axes[1, 1]
        ax4.plot(system_df['day'], system_df['communication_quality'], 
                'purple', marker='d', linewidth=2)
        ax4.axhline(y=90, color='orange', linestyle='--', alpha=0.7, label='Minimum Acceptable')
        ax4.set_xlabel('Mission Day')
        ax4.set_ylabel('Quality (%)')
        ax4.set_title('Communication System Quality')
        ax4.legend()
        ax4.grid(alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        # Summary statistics
        print("\n📈 Key Mission Metrics Summary:")
        print(f"Average Sleep Quality Score: {sleep_df['sleep_quality_score'].mean():.2f} (lower is better)")
        print(f"Average Sleep Duration: {sleep_df['sleep_duration'].mean():.2f} hours")
        print(f"Habitat Pressure Stability: ±{system_df['habitat_pressure'].std():.3f} psi")
        print(f"Communication Uptime: {system_df['communication_quality'].min():.1f}% minimum")
    
    def assign_section(self, author, section, contrib_type, deadline, notes=''):
        """Assign a section to an author"""
        self.collaboration_data['author'].append(author)
        self.collaboration_data['section'].append(section)
        self.collaboration_data['contribution_type'].append(contrib_type)
        self.collaboration_data['status'].append('assigned')
        self.collaboration_data['deadline'].append(deadline)
        self.collaboration_data['notes'].append(notes)
        
        print(f"✅ Assigned '{section}' to {author}")
        print(f"   Type: {contrib_type}")
        print(f"   Deadline: {deadline}")
    
    def show_assignments(self):
        """Display current author assignments"""
        if not self.collaboration_data['author']:
            print("❌ No assignments made yet")
            return
        
        df = pd.DataFrame(self.collaboration_data)
        print("🤝 Author Assignments:")
        print(df.to_string(index=False))
    
    def format_citation(self, citation_key, style='apa'):
        """Format citation in specified style"""
        if citation_key not in self.citations:
            available = ', '.join(self.citations.keys())
            print(f"❌ Citation not found. Available: {available}")
            return
        
        cite = self.citations[citation_key]
        
        if style == 'apa':
            formatted = f"{cite['authors']} ({cite['year']}). {cite['title']}. "
            
            if 'journal' in cite:
                formatted += f"{cite['journal']}, {cite['volume']}({cite['issue']}), {cite['pages']}."
                if 'doi' in cite:
                    formatted += f" https://doi.org/{cite['doi']}"
            elif 'conference' in cite:
                formatted += f"Paper presented at {cite['conference']}, {cite['location']}."
            
            print(formatted)
            return formatted
    
    def generate_bibliography(self):
        """Generate complete bibliography"""
        print("📚 Bibliography")
        print("=" * 20)
        
        for key in sorted(self.citations.keys()):
            print(f"\n{self.format_citation(key)}")
    
    def show_dashboard(self):
        """Display comprehensive workflow progress dashboard"""
        print("📊 ILMAH Workflow Dashboard")
        print("=" * 40)
        
        # Research sources count
        research_count = len(self.research_data['topic'])
        print(f"📚 Research Sources: {research_count}")
        
        # Paper sections status
        total_sections = len(self.paper_structure)
        completed_sections = sum(1 for s in self.paper_structure.values() if s['status'] == 'completed')
        print(f"📝 Completed Sections: {completed_sections}/{total_sections}")
        
        # Word count progress
        total_target = sum(s['word_count'] for s in self.paper_structure.values())
        print(f"📄 Target Word Count: {total_target}")
        
        # Assignments
        assignment_count = len(self.collaboration_data['author'])
        print(f"🤝 Active Assignments: {assignment_count}")
        
        # Citations
        citation_count = len(self.citations)
        print(f"📖 Citations Available: {citation_count}")
        
        print("\n🎯 Next Steps:")
        print("  1. Add more research sources")
        print("  2. Generate sample data for analysis")
        print("  3. Assign sections to team members")
        print("  4. Begin writing and data analysis")
    
    def export_all_data(self):
        """Export all workflow data to files"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Export research database
        if self.research_data['topic']:
            research_df = pd.DataFrame(self.research_data)
            filename = f"ILMAH_research_{timestamp}.csv"
            research_df.to_csv(filename, index=False)
            print(f"📁 Research database exported: {filename}")
        
        # Export assignments
        if self.collaboration_data['author']:
            collab_df = pd.DataFrame(self.collaboration_data)
            filename = f"ILMAH_assignments_{timestamp}.csv"
            collab_df.to_csv(filename, index=False)
            print(f"📁 Assignments exported: {filename}")
        
        # Export paper structure
        structure_data = []
        for section, details in self.paper_structure.items():
            structure_data.append({
                'section': section,
                'word_count': details['word_count'],
                'status': details['status'],
                'key_points': '; '.join(details['key_points'])
            })
        
        structure_df = pd.DataFrame(structure_data)
        filename = f"ILMAH_structure_{timestamp}.csv"
        structure_df.to_csv(filename, index=False)
        print(f"📁 Paper structure exported: {filename}")
        
        print(f"\n✅ All data exported with timestamp: {timestamp}")


def main():
    """Main function to initialize and run the workflow"""
    print("🚀 Initializing ILMAH Interactive Workflow...")
    
    # Create workflow instance
    workflow = ILMAHWorkflow()
    
    # Display welcome message
    workflow.welcome()
    
    # Make workflow available globally
    globals()['workflow'] = workflow
    
    print("\n" + "="*60)
    print("🎯 WORKFLOW READY!")
    print("="*60)
    print("\nThe 'workflow' object is now available with all commands.")
    print("Type 'workflow.help()' to see all available commands.")
    print("\n📋 Quick Start:")
    print("  workflow.show_structure()      # View paper structure")
    print("  workflow.generate_sample_data() # Create sample data")
    print("  workflow.create_mission_dashboard() # View analysis")
    print("  workflow.show_dashboard()      # Overall progress")
    

if __name__ == "__main__":
    main()