"""
Visualization components for benchmark results
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import streamlit as st

class Visualizer:
    @staticmethod
    def plot_accuracy_comparison(df: pd.DataFrame):
        """Plot accuracy comparison across models"""
        if df.empty:
            st.warning("No data to visualize")
            return
        
        fig = px.bar(
            df.groupby(['provider', 'model'])['accuracy'].mean().reset_index(),
            x='model', 
            y='accuracy',
            color='provider',
            title='Model Accuracy Comparison',
            labels={'accuracy': 'Average Accuracy', 'model': 'Model'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def plot_category_performance(df: pd.DataFrame):
        """Plot performance by test category"""
        if df.empty:
            return
        
        category_perf = df.groupby(['category', 'provider', 'model'])['accuracy'].mean().reset_index()
        
        fig = px.box(
            category_perf,
            x='category',
            y='accuracy', 
            color='provider',
            title='Performance by Test Category'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def plot_response_time(df: pd.DataFrame):
        """Plot response time comparison"""
        if df.empty:
            return
        
        time_data = df.groupby(['provider', 'model'])['response_time'].mean().reset_index()
        
        fig = px.scatter(
            time_data,
            x='response_time',
            y='model',
            color='provider',
            size='response_time',
            title='Average Response Time by Model',
            labels={'response_time': 'Response Time (seconds)'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    @staticmethod
    def create_results_table(df: pd.DataFrame):
        """Create detailed results table"""
        if df.empty:
            st.warning("No results to display")
            return
        
        # Display summary table
        summary = df.groupby(['provider', 'model']).agg({
            'accuracy': ['mean', 'std'],
            'response_time': 'mean',
            'test_id': 'count'
        }).round(3)
        
        summary.columns = ['Avg Accuracy', 'Accuracy Std', 'Avg Response Time', 'Test Count']
        st.subheader("Summary Results")
        st.dataframe(summary)
        
        # Display detailed results
        st.subheader("Detailed Results")
        display_cols = ['test_id', 'category', 'provider', 'model', 'accuracy', 'response_time']
        st.dataframe(df[display_cols])
