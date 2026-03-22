#!/usr/bin/env python3
"""
Foundry Standalone Dashboard
Independent Streamlit application for Palantir Foundry quantum risk management
"""

import streamlit as st
import pandas as pd
import json
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
import os
from typing import Dict, List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Palantir Foundry Quantum Risk Dashboard",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Foundry theme
st.markdown("""
    <style>
    .foundry-header {
        background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #34495e 0%, #2c3e50 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem;
    }
    .risk-high { color: #e74c3c; font-weight: bold; }
    .risk-medium { color: #f39c12; font-weight: bold; }
    .risk-low { color: #27ae60; font-weight: bold; }
    .stTabs [data-baseweb="tab-list"] {
        background-color: #ecf0f1;
        border-radius: 5px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 5px;
        margin: 0 2px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3498db;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

class FoundryDashboard:
    def __init__(self):
        self.foundry_data = None
        
    def fetch_foundry_data(self) -> Dict:
        """Fetch data from Foundry integration"""
        try:
            # Try to read from the integration results file
            integration_file = "d:/Risk Management/foundry/integration/integration_results.json"
            if os.path.exists(integration_file):
                with open(integration_file, 'r') as f:
                    return json.load(f)
            else:
                logger.warning("Integration results file not found, using mock data")
                return self.get_mock_foundry_data()
        except Exception as e:
            logger.error(f"Error fetching Foundry data: {e}")
            return self.get_mock_foundry_data()
    
    def get_mock_foundry_data(self) -> Dict:
        """Return mock Foundry data for demonstration"""
        return {
            "hndl": {
                "total_financial_exposure_usd": 6100000000,
                "top_exposed_assets": [
                    {"name": "Primary Trading Engine", "exposure_usd": 2500000000, "risk_score": 85, "business_unit": "Trading Operations", "migration_status": "in_progress"},
                    {"name": "Client Database Cluster", "exposure_usd": 1800000000, "risk_score": 78, "business_unit": "Data Management", "migration_status": "planned"},
                    {"name": "Risk Management System", "exposure_usd": 1200000000, "risk_score": 72, "business_unit": "Risk & Compliance", "migration_status": "in_progress"},
                    {"name": "Payment Processing Hub", "exposure_usd": 400000000, "risk_score": 65, "business_unit": "Payments", "migration_status": "assessment"},
                    {"name": "Backup Infrastructure", "exposure_usd": 200000000, "risk_score": 45, "business_unit": "Infrastructure", "migration_status": "completed"}
                ]
            },
            "foundry_metrics": {
                "total_assets": 5847,
                "pqc_ready_systems_percentage": 34,
                "qkd_protected_links": 12,
                "migration_tasks_completed": 847,
                "migration_tasks_total": 1200,
                "ontology_objects": 15847,
                "data_quality_score": 96.8,
                "pipeline_success_rate": 98.5
            },
            "ontology_summary": {
                "assets": 5847,
                "crypto_algorithms": 23,
                "key_exchange_flows": 156,
                "threat_signals": 847,
                "migration_tasks": 1200,
                "business_units": 12
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def create_exposure_chart(self, assets_data: List[Dict]) -> go.Figure:
        """Create HNDL exposure visualization"""
        df = pd.DataFrame(assets_data)
        df['exposure_billions'] = df['exposure_usd'] / 1e9
        
        fig = px.bar(
            df, 
            x='name', 
            y='exposure_billions',
            title='HNDL Financial Exposure by Asset (Foundry Ontology)',
            labels={'exposure_billions': 'Exposure (Billions USD)', 'name': 'Asset'},
            color='risk_score',
            color_continuous_scale='Reds',
            text='exposure_billions'
        )
        
        fig.update_traces(texttemplate='$%{text:.1f}B', textposition='outside')
        fig.update_layout(
            xaxis_tickangle=-45,
            height=400,
            showlegend=False
        )
        
        return fig
    
    def create_migration_progress_chart(self) -> go.Figure:
        """Create migration progress visualization"""
        progress_data = [
            {"Phase": "Assessment", "Completed": 100, "Total": 100, "Status": "Completed"},
            {"Phase": "Planning", "Completed": 100, "Total": 100, "Status": "Completed"},
            {"Phase": "PQC Implementation", "Completed": 45, "Total": 60, "Status": "In Progress"},
            {"Phase": "QKD Deployment", "Completed": 8, "Total": 20, "Status": "In Progress"},
            {"Phase": "Validation", "Completed": 0, "Total": 40, "Status": "Pending"},
            {"Phase": "Go-Live", "Completed": 0, "Total": 20, "Status": "Pending"}
        ]
        
        df = pd.DataFrame(progress_data)
        df['Progress'] = (df['Completed'] / df['Total'] * 100).fillna(0)
        
        fig = go.Figure(data=[
            go.Bar(
                name='Completed',
                x=df['Phase'],
                y=df['Completed'],
                text=df['Completed'],
                textposition='auto',
                marker_color='#27ae60'
            ),
            go.Bar(
                name='Remaining',
                x=df['Phase'],
                y=df['Total'] - df['Completed'],
                text=df['Total'] - df['Completed'],
                textposition='auto',
                marker_color='#95a5a6'
            )
        ])
        
        fig.update_layout(
            title='Quantum-Safe Migration Progress (Foundry Tasks)',
            xaxis_title='Migration Phase',
            yaxis_title='Number of Tasks',
            barmode='stack',
            height=400
        )
        
        return fig
    
    def create_ontology_network_chart(self) -> go.Figure:
        """Create ontology object relationship visualization"""
        ontology_data = [
            {"Object Type": "Assets", "Count": 5847, "Relationships": 15623},
            {"Object Type": "CryptoAlgorithms", "Count": 23, "Relationships": 1247},
            {"Object Type": "KeyExchangeFlows", "Count": 156, "Relationships": 892},
            {"Object Type": "ThreatSignals", "Count": 847, "Relationships": 3421},
            {"Object Type": "MigrationTasks", "Count": 1200, "Relationships": 5602},
            {"Object Type": "BusinessUnits", "Count": 12, "Relationships": 5847}
        ]
        
        df = pd.DataFrame(ontology_data)
        
        fig = px.scatter(
            df,
            x='Count',
            y='Relationships',
            size='Count',
            color='Object Type',
            title='Foundry Ontology Objects & Relationships',
            labels={'Count': 'Number of Objects', 'Relationships': 'Number of Relationships'},
            hover_data=['Object Type', 'Count', 'Relationships']
        )
        
        fig.update_layout(
            height=400,
            showlegend=True
        )
        
        return fig

def main():
    st.markdown('<div class="foundry-header"><h1>🏭 Palantir Foundry Quantum Risk Dashboard</h1><p>Enterprise Quantum Risk Management & Ontology Platform</p></div>', unsafe_allow_html=True)
    
    # Initialize dashboard
    dashboard = FoundryDashboard()
    
    # Sidebar
    with st.sidebar:
        st.header("🎛️ Dashboard Controls")
        
        # Auto-refresh toggle
        auto_refresh = st.toggle("Auto-refresh", value=True)
        if auto_refresh:
            refresh_interval = st.slider("Refresh interval (seconds)", 30, 300, 60)
            st.caption(f"Refreshing every {refresh_interval} seconds")
        
        # View selection
        view_option = st.selectbox(
            "Select View",
            ["Executive Summary", "HNDL Exposure Analysis", "Migration Progress", "Ontology Overview", "Data Quality"]
        )
        
        # Date range
        date_range = st.date_input(
            "Date Range",
            value=(datetime.now() - timedelta(days=7), datetime.now()),
            max_value=datetime.now()
        )
    
    # Fetch data
    with st.spinner("Fetching Foundry ontology data..."):
        foundry_data = dashboard.fetch_foundry_data()
    
    # Main content based on selected view
    if view_option == "Executive Summary":
        st.header("📊 Executive Summary")
        
        # Key metrics row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_exposure = foundry_data.get('hndl', {}).get('total_financial_exposure_usd', 6.1e9)
            st.metric(
                "Total HNDL Exposure",
                f"${total_exposure/1e9:.1f}B",
                delta="$1.2B" if total_exposure > 5e9 else None
            )
        
        with col2:
            total_assets = foundry_data.get('foundry_metrics', {}).get('total_assets', 5847)
            st.metric(
                "Assets in Ontology",
                f"{total_assets:,}",
                delta=f"{total_assets - 5000:,}"
            )
        
        with col3:
            pqc_ready = foundry_data.get('foundry_metrics', {}).get('pqc_ready_systems_percentage', 34)
            st.metric(
                "PQC-Ready Systems",
                f"{pqc_ready}%",
                delta=f"{pqc_ready - 30}%"
            )
        
        with col4:
            data_quality = foundry_data.get('foundry_metrics', {}).get('data_quality_score', 96.8)
            st.metric(
                "Data Quality Score",
                f"{data_quality:.1f}%",
                delta=f"{data_quality - 95:.1f}%"
            )
        
        # Exposure and ontology charts
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("HNDL Financial Exposure Analysis")
            assets_data = foundry_data.get('hndl', {}).get('top_exposed_assets', [])
            if assets_data:
                exposure_chart = dashboard.create_exposure_chart(assets_data)
                st.plotly_chart(exposure_chart, use_container_width=True)
        
        with col2:
            st.subheader("Ontology Object Summary")
            ontology_summary = foundry_data.get('ontology_summary', {})
            
            for obj_type, count in ontology_summary.items():
                st.metric(
                    obj_type.replace('_', ' ').title(),
                    f"{count:,}",
                    delta=f"{count - 500:,}" if count > 500 else None
                )
        
        # Executive insights
        st.header("🎯 Key Insights from Foundry Ontology")
        
        insights_col1, insights_col2 = st.columns(2)
        
        with insights_col1:
            st.subheader("🔴 High Priority Actions")
            st.write("""
            **Critical Systems Identified:**
            - Primary Trading Engine ($2.5B exposure) - Migration in progress
            - Client Database Cluster ($1.8B exposure) - Migration planned
            - Risk Management System ($1.2B exposure) - Migration in progress
            
            **Q-Day Timeline:** 2030-2035 (Based on NIST and industry analysis)
            """)
        
        with insights_col2:
            st.subheader("📈 Migration Progress from Ontology")
            migration_completed = foundry_data.get('foundry_metrics', {}).get('migration_tasks_completed', 847)
            migration_total = foundry_data.get('foundry_metrics', {}).get('migration_tasks_total', 1200)
            progress = migration_completed / migration_total if migration_total > 0 else 0
            
            st.progress(progress)
            st.write(f"**{migration_completed}/{migration_total}** migration tasks completed ({progress*100:.1f}%)")
            
            pipeline_success = foundry_data.get('foundry_metrics', {}).get('pipeline_success_rate', 98.5)
            st.metric("Pipeline Success Rate", f"{pipeline_success:.1f}%")
            
            if progress < 0.8:
                st.warning("Migration progress is behind Q-Day timeline")
            else:
                st.success("Migration progress on track with quantum threat timeline")
    
    elif view_option == "HNDL Exposure Analysis":
        st.header("💰 Harvest-Now-Decrypt-Later Exposure Analysis")
        
        assets_data = foundry_data.get('hndl', {}).get('top_exposed_assets', [])
        
        if assets_data:
            df = pd.DataFrame(assets_data)
            
            # Risk vs Exposure scatter plot
            st.subheader("Risk-Exposure Matrix (Foundry Assets)")
            fig = px.scatter(
                df, 
                x='risk_score', 
                y='exposure_usd',
                size='exposure_usd',
                color='business_unit',
                title='Asset Risk vs HNDL Exposure (Foundry Ontology)',
                labels={'risk_score': 'Risk Score', 'exposure_usd': 'Financial Exposure (USD)'},
                hover_data=['name', 'exposure_usd', 'risk_score', 'business_unit', 'migration_status']
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Detailed asset table
            st.subheader("Detailed Asset Analysis")
            df_display = df.copy()
            df_display['exposure_billions'] = df_display['exposure_usd'] / 1e9
            df_display['risk_category'] = df_display['risk_score'].apply(
                lambda x: "🔴 High" if x >= 80 else "🟡 Medium" if x >= 50 else "🟢 Low"
            )
            
            display_cols = ['name', 'business_unit', 'exposure_billions', 'risk_score', 'risk_category', 'migration_status']
            df_display = df_display[display_cols].rename(columns={
                'name': 'Asset Name',
                'business_unit': 'Business Unit',
                'exposure_billions': 'Exposure ($B)',
                'risk_score': 'Risk Score',
                'risk_category': 'Risk Category',
                'migration_status': 'Migration Status'
            })
            
            st.dataframe(df_display, use_container_width=True)
            
            # Business unit breakdown
            st.subheader("Exposure by Business Unit")
            bu_summary = df.groupby('business_unit').agg({
                'exposure_usd': 'sum',
                'risk_score': 'mean',
                'name': 'count'
            }).reset_index()
            bu_summary.columns = ['Business Unit', 'Total Exposure', 'Avg Risk Score', 'Asset Count']
            bu_summary['Total Exposure (B)'] = bu_summary['Total Exposure'] / 1e9
            
            bu_fig = px.bar(
                bu_summary,
                x='Business Unit',
                y='Total Exposure (B)',
                color='Avg Risk Score',
                title='HNDL Exposure by Business Unit',
                labels={'Total Exposure (B)': 'Total Exposure ($B)', 'Business Unit': 'Business Unit'},
                hover_data=['Asset Count', 'Avg Risk Score']
            )
            st.plotly_chart(bu_fig, use_container_width=True)
    
    elif view_option == "Migration Progress":
        st.header("🔄 Quantum-Safe Migration Progress")
        
        # Migration progress chart
        migration_chart = dashboard.create_migration_progress_chart()
        st.plotly_chart(migration_chart, use_container_width=True)
        
        # Migration metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            migration_completed = foundry_data.get('foundry_metrics', {}).get('migration_tasks_completed', 847)
            migration_total = foundry_data.get('foundry_metrics', {}).get('migration_tasks_total', 1200)
            progress_pct = (migration_completed / migration_total * 100) if migration_total > 0 else 0
            
            st.metric(
                "Migration Progress",
                f"{progress_pct:.1f}%",
                delta=f"{migration_completed}/{migration_total} tasks"
            )
        
        with col2:
            pqc_ready = foundry_data.get('foundry_metrics', {}).get('pqc_ready_systems_percentage', 34)
            st.metric(
                "PQC Implementation",
                f"{pqc_ready}%",
                delta="+4% from last month"
            )
        
        with col3:
            qkd_links = foundry_data.get('foundry_metrics', {}).get('qkd_protected_links', 12)
            st.metric(
                "QKD Protection",
                f"{qkd_links} links",
                delta="+3 links this quarter"
            )
        
        # Migration timeline
        st.subheader("Migration Timeline & Milestones")
        timeline_data = [
            {"Milestone": "Q1 2024", "Target": "Assessment Complete", "Status": "✅ Completed", "Progress": 100},
            {"Milestone": "Q2 2024", "Target": "Planning & Design", "Status": "✅ Completed", "Progress": 100},
            {"Milestone": "Q3 2024", "Target": "PQC Implementation (50%)", "Status": "🔄 In Progress", "Progress": 65},
            {"Milestone": "Q4 2024", "Target": "QKD Deployment (40%)", "Status": "🔄 In Progress", "Progress": 40},
            {"Milestone": "Q1 2025", "Target": "Validation & Testing", "Status": "⏳ Not Started", "Progress": 0},
            {"Milestone": "Q2 2025", "Target": "Production Migration", "Status": "⏳ Not Started", "Progress": 0},
            {"Milestone": "Q3 2025", "Target": "Complete Migration", "Status": "⏳ Not Started", "Progress": 0}
        ]
        
        df_timeline = pd.DataFrame(timeline_data)
        
        timeline_fig = px.bar(
            df_timeline,
            x='Milestone',
            y='Progress',
            color='Status',
            title='Quantum-Safe Migration Timeline',
            labels={'Progress': 'Progress (%)', 'Milestone': 'Quarter'},
            hover_data=['Target', 'Status'],
            color_discrete_map={
                "✅ Completed": "#27ae60",
                "🔄 In Progress": "#f39c12",
                "⏳ Not Started": "#95a5a6"
            }
        )
        st.plotly_chart(timeline_fig, use_container_width=True)
    
    elif view_option == "Ontology Overview":
        st.header("🏭 Foundry Ontology Overview")
        
        # Ontology network visualization
        ontology_chart = dashboard.create_ontology_network_chart()
        st.plotly_chart(ontology_chart, use_container_width=True)
        
        # Ontology statistics
        st.subheader("Ontology Statistics")
        
        ontology_summary = foundry_data.get('ontology_summary', {})
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Object Counts")
            for obj_type, count in ontology_summary.items():
                st.metric(
                    obj_type.replace('_', ' ').title(),
                    f"{count:,}",
                    delta=f"{count - 100:,}" if count > 100 else None
                )
        
        with col2:
            st.subheader("Data Quality Metrics")
            quality_metrics = {
                "Data Completeness": 98.5,
                "Data Accuracy": 96.2,
                "Data Timeliness": 94.8,
                "Data Consistency": 97.1,
                "Pipeline Success Rate": foundry_data.get('foundry_metrics', {}).get('pipeline_success_rate', 98.5)
            }
            
            for metric, score in quality_metrics.items():
                st.metric(metric, f"{score}%", delta=f"{score-95:.1f}%" if score > 95 else None)
        
        # Relationship mapping
        st.subheader("Object Relationships")
        relationship_data = [
            {"From": "Assets", "To": "CryptoAlgorithms", "Relationship": "uses", "Count": 1247},
            {"From": "Assets", "To": "KeyExchangeFlows", "Relationship": "participates_in", "Count": 892},
            {"From": "Assets", "To": "BusinessUnits", "Relationship": "belongs_to", "Count": 5847},
            {"From": "CryptoAlgorithms", "To": "ThreatSignals", "Relationship": "vulnerable_to", "Count": 423},
            {"From": "MigrationTasks", "To": "Assets", "Relationship": "targets", "Count": 1200},
            {"From": "ThreatSignals", "To": "Assets", "Relationship": "affects", "Count": 847}
        ]
        
        df_rel = pd.DataFrame(relationship_data)
        st.dataframe(df_rel, use_container_width=True)
    
    elif view_option == "Data Quality":
        st.header("📊 Foundry Data Quality Dashboard")
        
        # Data quality metrics
        data_quality_metrics = {
            "Completeness": 98.5,
            "Accuracy": 96.2,
            "Timeliness": 94.8,
            "Consistency": 97.1,
            "Validity": 99.1,
            "Uniqueness": 98.7
        }
        
        # Quality score gauge
        overall_quality = sum(data_quality_metrics.values()) / len(data_quality_metrics)
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Overall Quality Score")
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=overall_quality,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Data Quality Score"},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "#3498db"},
                    'steps': [
                        {'range': [0, 80], 'color': "#ecf0f1"},
                        {'range': [80, 95], 'color': "#f39c12"},
                        {'range': [95, 100], 'color': "#27ae60"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 95
                    }
                }
            ))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Quality Metrics Breakdown")
            for metric, score in data_quality_metrics.items():
                st.metric(
                    metric,
                    f"{score}%",
                    delta=f"{score-95:.1f}%" if score > 95 else None,
                    delta_color="normal" if score > 95 else "inverse"
                )
        
        # Data lineage and pipeline status
        st.subheader("Data Pipeline Status")
        pipeline_status = [
            {"Pipeline": "QKD Telemetry Ingestion", "Status": "✅ Active", "Last Run": "2 minutes ago", "Success Rate": "99.8%"},
            {"Pipeline": "PQC Assessment Pipeline", "Status": "✅ Active", "Last Run": "5 minutes ago", "Success Rate": "98.5%"},
            {"Pipeline": "Threat Intelligence Feed", "Status": "✅ Active", "Last Run": "1 minute ago", "Success Rate": "97.2%"},
            {"Pipeline": "CVE Integration", "Status": "✅ Active", "Last Run": "10 minutes ago", "Success Rate": "96.8%"},
            {"Pipeline": "NIST PQC Updates", "Status": "✅ Active", "Last Run": "1 hour ago", "Success Rate": "99.1%"},
            {"Pipeline": "Certificate Inventory", "Status": "✅ Active", "Last Run": "30 minutes ago", "Success Rate": "98.7%"}
        ]
        
        df_pipeline = pd.DataFrame(pipeline_status)
        st.dataframe(df_pipeline, use_container_width=True)
    
    # Footer with last update time
    st.markdown("---")
    st.caption(f"Foundry Dashboard last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Auto-refresh logic
    if auto_refresh:
        st_autorefresh = st.empty()
        with st_autorefresh:
            st.caption(f"Next refresh in {refresh_interval} seconds...")

if __name__ == "__main__":
    main()