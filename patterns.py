"""15 LLM Prompt Engineering Patterns — production-ready implementations."""
from dataclasses import dataclass
from typing import Callable, Optional

@dataclass
class PromptPattern:
    name: str
    template: str
    description: str
    best_for: str
    token_multiplier: float = 1.0

PATTERNS = {
    "chain_of_verification": PromptPattern(
        name="Chain of Verification",
        template="""Answer: {question}

Before finalizing:
1. List 3 assumptions you made
2. Verify each assumption
3. Revise if needed
4. Final verified answer:""",
        description="LLM verifies its own output before returning",
        best_for="Factual queries, math, logic",
        token_multiplier=2.0,
    ),
    "persona_layering": PromptPattern(
        name="Persona Layering",
        template="""You are simultaneously:
{personas}

Analyze from ALL perspectives:
{input}""",
        description="Stack multiple expert personas",
        best_for="Code review, analysis, creative tasks",
        token_multiplier=1.5,
    ),
    "output_anchoring": PromptPattern(
        name="Output Anchoring",
        template="""Fill in EXACTLY this structure:
{schema}

Input: {input}""",
        description="Force structured output with skeleton",
        best_for="Data extraction, structured summaries",
        token_multiplier=1.0,
    ),
    "negative_prompting": PromptPattern(
        name="Negative Prompting",
        template="""{task}

DO NOT:
{constraints}

Input: {input}""",
        description="Specify what NOT to do",
        best_for="Summaries, rewriting, style control",
        token_multiplier=1.0,
    ),
    "progressive_disclosure": PromptPattern(
        name="Progressive Disclosure",
        template="Step {step_num}: {instruction}\nContext from previous steps: {context}",
        description="Feed context incrementally across multiple calls",
        best_for="Complex analysis, multi-step reasoning",
        token_multiplier=3.0,
    ),
    "few_shot_contrast": PromptPattern(
        name="Few-Shot Contrast",
        template="""Good example: {good_example}
Bad example: {bad_example}
Why good is better: {explanation}

Now do the same for: {input}""",
        description="Show both good and bad examples",
        best_for="Classification, quality control, style matching",
        token_multiplier=1.5,
    ),
    "recursive_refinement": PromptPattern(
        name="Recursive Refinement",
        template="""Draft: {draft}

Critique this draft — find 3 weaknesses.
Then rewrite fixing ALL weaknesses.
Rate the new version 1-10.
If < 8, repeat.""",
        description="LLM critiques and improves its own output",
        best_for="Writing, code generation, creative work",
        token_multiplier=3.0,
    ),
    "context_compression": PromptPattern(
        name="Context Compression",
        template="""Summarize this into key facts only (max {max_tokens} tokens):
{long_context}

Now answer using ONLY the summary: {question}""",
        description="Compress long context before reasoning",
        best_for="Long documents, RAG, research",
        token_multiplier=1.2,
    ),
    "role_debate": PromptPattern(
        name="Role Debate",
        template="""Argue FOR {topic}: [3 points]
Argue AGAINST {topic}: [3 points]
Synthesize: which side has stronger evidence?
Final recommendation:""",
        description="LLM debates both sides before deciding",
        best_for="Decision making, risk assessment",
        token_multiplier=2.5,
    ),
    "guardrail_sandwich": PromptPattern(
        name="Guardrail Sandwich",
        template="""RULES (never violate):
{rules}

TASK: {task}

REMINDER — re-check your output against rules above before responding.""",
        description="Place constraints before AND after the task",
        best_for="Safety, compliance, format control",
        token_multiplier=1.1,
    ),
}

def get_pattern(name: str) -> Optional[PromptPattern]:
    return PATTERNS.get(name)

def list_patterns() -> list[str]:
    return [f"{p.name} — {p.description}" for p in PATTERNS.values()]

if __name__ == "__main__":
    for p in list_patterns():
        print(f"  • {p}")
