"""
Agents module for AI Agent Idea Generator

This module contains three specialized agents:
- generator: Generates AI agent use case ideas
- advisor: Provides implementation advice
- researcher: Researches latest AI agent trends
- workflow: Orchestrates agents to work together
"""

from .generator import generate_ideas
from .advisor import give_advice
from .researcher import research_topic
from .workflow import run_workflow, call_researcher_for_context

__all__ = [
    "generate_ideas",
    "give_advice",
    "research_topic",
    "run_workflow",
    "call_researcher_for_context"
]
