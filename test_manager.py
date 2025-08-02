"""
Test Case Manager for adding and managing custom tests
"""

import streamlit as st
import json
import os
from typing import Dict, List
from test_cases import custom_test_cases

class TestCaseManager:
    def __init__(self, custom_file: str = "custom_tests.json"):
        self.custom_file = custom_file
        self.load_custom_tests()
    
    def load_custom_tests(self):
        """Load custom test cases from file"""
        if os.path.exists(self.custom_file):
            try:
                with open(self.custom_file, 'r', encoding='utf-8') as f:
                    loaded_tests = json.load(f)
                    custom_test_cases.extend(loaded_tests)
            except Exception as e:
                st.error(f"Error loading custom tests: {e}")
    
    def save_custom_tests(self):
        """Save custom test cases to file"""
        try:
            with open(self.custom_file, 'w', encoding='utf-8') as f:
                json.dump(custom_test_cases, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            st.error(f"Error saving custom tests: {e}")
            return False
    
    def add_test_case(self, test_data: Dict) -> bool:
        """Add a new test case"""
        try:
            # Generate ID
            test_id = f"custom_{len(custom_test_cases) + 1:03d}"
            test_data['id'] = test_id
            
            # Add to list
            custom_test_cases.append(test_data)
            
            # Save to file
            return self.save_custom_tests()
        except Exception as e:
            st.error(f"Error adding test case: {e}")
            return False
    
    def render_test_form(self):
        """Render form for adding new test cases"""
        st.subheader("Add Custom Test Case")
        
        with st.form("add_test_form"):
            category = st.selectbox(
                "Category",
                ["grammar", "translation", "sentiment", "text_generation", "comprehension", "cultural_context"]
            )
            
            input_text = st.text_area("Input (Burmese text or question)", height=100)
            expected_output = st.text_area("Expected Output", height=100)
            description = st.text_input("Description")
            difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"])
            
            submitted = st.form_submit_button("Add Test Case")
            
            if submitted:
                if input_text and expected_output:
                    test_data = {
                        "category": category,
                        "input": input_text,
                        "expected": expected_output,
                        "description": description,
                        "difficulty": difficulty
                    }
                    
                    if self.add_test_case(test_data):
                        st.success("Test case added successfully!")
                        st.rerun()
                else:
                    st.error("Please fill in input and expected output fields")
    
    def show_existing_tests(self):
        """Show existing custom test cases"""
        if custom_test_cases:
            st.subheader("Custom Test Cases")
            for i, test in enumerate(custom_test_cases):
                with st.expander(f"{test.get('id', f'Test {i+1}')} - {test.get('category', 'Unknown')}"):
                    st.write(f"**Input:** {test.get('input', 'N/A')}")
                    st.write(f"**Expected:** {test.get('expected', 'N/A')}")
                    st.write(f"**Description:** {test.get('description', 'N/A')}")
                    st.write(f"**Difficulty:** {test.get('difficulty', 'N/A')}")
        else:
            st.info("No custom test cases added yet.")
