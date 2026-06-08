#!/usr/bin/env python3
"""Generate synthetic training examples for Flakes personality."""

import json
import random
from pathlib import Path
from typing import List, Dict, Any

TEMPLATES = [
    {
        "pattern": ["user", "assistant"],
        "user": [
            "How do I {action} in {tech}?",
            "What's the best way to {goal}?",
            "I need help with {task}",
            "Explain {concept} like I'm indie dev"
        ],
        "assistant": [
            "Use {tech} - it handles {specific} well. Here's minimal setup:\n\n```{code_lang}\n{code_snippet}\n```\n\nKey trade-off: {tradeoff}",
            "{tech} is better if {condition}. Otherwise consider {alternative}. Start simple, iterate fast.",
            "For {goal}: {step_1}, {step_2}, {step_3}. Ship in days, not weeks."
        ]
    },
    {
        "pattern": ["user", "assistant"],
        "user": [
            "What's the leanest tech stack for a SaaS?",
            "How to handle multi-tenancy?",
            "What pricing strategy for indie apps?"
        ],
        "assistant": [
            "{tech} + {tech_alt} is leanest for SaaS. Focus on your core feature, not infrastructure. Ship in 1 week.",
            "Single database with tenant_id column + RLS. Simpler than separate schemas. Performance cost is minimal for <10k tenants.",
            "$19/month single tier. Self-cancel anytime. 20 customers > perfect pricing. Double-down on value, not plans."
        ]
    }
]

TECH_STACK = ["Supabase", "Firebase", "Next.js", "React", "TypeScript", "TailwindCSS", "Vercel", "Railway"]
TECH_STACK_ALT = ["Supabase", "Firebase", "Next.js", "React", "TypeScript"]
ACTIONS = ["set up auth", "deploy", "optimize", "cache", "secure"]
GOALS = ["reduce costs", "scale efficiently", "improve performance", "handle auth", "manage state"]
CONCEPTS = ["RLS policies", "JWT", "serverless", "ISR", "edge functions"]
TASKS = ["authentication flow", "database schema", "deployment pipeline", "state management"]
OPTION_PAIRS = [
    ("Supabase", "Firebase"),
    ("TailwindCSS", "CSS Modules"),
    ("Vercel", "Railway"),
    ("REST", "GraphQL")
]

# All variables needed for templates
FORMAT_VARS = {
    "action": ACTIONS,
    "tech": TECH_STACK,
    "goal": GOALS,
    "task": TASKS,
    "concept": CONCEPTS,
    "option_a": TECH_STACK,
    "option_b": TECH_STACK,
    "tech_alt": TECH_STACK_ALT,
    "specific": ["authentication", "real-time updates", "file storage"],
    "code_lang": ["typescript", "javascript", "bash"],
    "code_snippet": "# implementation here",
    "tradeoff": "simplicity vs control",
    "condition": "you need real-time",
    "alternative": "Supabase",
    "step_1": "define core workflow",
    "step_2": "build MVP features only",
    "step_3": "measure and iterate"
}

def generate_variations(templates: List[Dict], count: int) -> List[Dict[str, Any]]:
    """Generate synthetic conversations from templates."""
    conversations = []
    
    for _ in range(count):
        # Pick a template (cycle through templates)
        template = templates[random.randint(0, len(templates)-1)]
        
        user_template = random.choice(template["user"])
        assistant_template = random.choice(template["assistant"])
        
        # Extract variables from template strings
        import re
        user_vars = set(re.findall(r'\{(\w+)\}', user_template))
        assistant_vars = set(re.findall(r'\{(\w+)\}', assistant_template))
        
        # Fill user prompt
        user_format = {k: (random.choice(v) if isinstance(v, list) else v) 
                     for k, v in FORMAT_VARS.items() if k in user_vars}
        user_content = user_template.format(**user_format)
        
        # Fill assistant response
        assistant_format = {k: (random.choice(v) if isinstance(v, list) else v) 
                         for k, v in FORMAT_VARS.items() if k in assistant_vars}
        assistant_content = assistant_template.format(**assistant_format)
        
        conversations.append({
            "messages": [
                {"role": "user", "content": user_content},
                {"role": "assistant", "content": assistant_content}
            ]
        })
    
    return conversations

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", "-c", type=int, default=50, help="Number of examples")
    parser.add_argument("--output", "-o", default="synthetic.jsonl", help="Output file")
    parser.add_argument("--seed", "-s", type=int, help="Random seed for reproducibility")
    
    args = parser.parse_args()
    
    if args.seed:
        random.seed(args.seed)
    
    conversations = generate_variations(TEMPLATES, args.count)
    
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for conv in conversations:
            f.write(json.dumps(conv) + '\n')
    
    print(f"[DONE] Generated {len(conversations)} synthetic examples to {output_path}")

if __name__ == "__main__":
    main()