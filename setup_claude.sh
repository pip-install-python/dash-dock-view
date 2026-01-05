#!/bin/bash
#
# Dash Claude Code Boilerplate Generator
#
# Generates a .claude folder structure optimized for Dash/DMC projects
# with Claude Code integration.
#
# Usage:
#   chmod +x setup-claude.sh
#   ./setup-claude.sh [project-name]
#
# Author: Pip Install Python
# Reference: https://pip-install-python.com
#

set -e

PROJECT_NAME="${1:-MyDashApp}"
CLAUDE_DIR=".claude"

echo "🚀 Setting up Claude Code structure for: $PROJECT_NAME"
echo ""

# Create directory structure
echo "📁 Creating directory structure..."
mkdir -p "$CLAUDE_DIR"/{agents,support_files,tasks}

# Function to create file with content
create_file() {
    local filepath="$1"
    local content="$2"
    echo "$content" > "$filepath"
    echo "  ✅ Created: $filepath"
}

# =============================================================================
# CLAUDE.md - Main Project Guide
# =============================================================================
cat > "$CLAUDE_DIR/CLAUDE.md" << 'HEREDOC'
# Claude Code Project Guide - [PROJECT_NAME]

## Project Overview

**[PROJECT_NAME]** is a web application built with Plotly Dash and Dash Mantine Components.

> Replace this section with your project's purpose and business context.

---

## Technology Stack

### Core Framework
- **Python 3.11+** - Required runtime
- **Dash 3.x** - Primary web framework (built on Flask)
- **Flask 3.x** - Underlying server framework

### UI Components
- **Dash Mantine Components (DMC) 2.4+** - Primary UI library
- **Dash Iconify** - Icon library (Tabler icons)

### Database (if applicable)
- **PostgreSQL** - Primary database
- **SQLAlchemy 2.0+** - ORM

---

## Quick Start

```bash
pip install -r requirements.txt
python app.py
```

---

## Resources

- **DMC Documentation**: https://www.dash-mantine-components.com
- **DMC LLM Reference**: https://www.dash-mantine-components.com/assets/llms.txt
- **Dash Documentation**: https://dash.plotly.com
- **Pip Install Python**: https://pip-install-python.com

---

## Agent Reference

| Agent | Domain | When to Use |
|-------|--------|-------------|
| `ui-ux-designer` | DMC, theming | Any UI component work |
| `callback-specialist` | Callbacks | Callback patterns, debugging |
| `database` | SQLAlchemy | Model changes, queries |
| `debugger` | Troubleshooting | Error tracing |

See `.claude/agents/` for full agent configurations.
HEREDOC

# Replace placeholder with actual project name
sed -i "s/\[PROJECT_NAME\]/$PROJECT_NAME/g" "$CLAUDE_DIR/CLAUDE.md"
echo "  ✅ Created: $CLAUDE_DIR/CLAUDE.md"

# =============================================================================
# context.md - Project Context
# =============================================================================
cat > "$CLAUDE_DIR/context.md" << 'HEREDOC'
# Project Context

## Overview

Brief description of what this application does.

## Current Focus

- [ ] Current task 1
- [ ] Current task 2

## Key Considerations

1. Use theme color names, not hex values
2. Always use page-specific ID prefixes
3. Use context manager for database sessions
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/context.md"

# =============================================================================
# architecture.md - System Architecture
# =============================================================================
cat > "$CLAUDE_DIR/architecture.md" << 'HEREDOC'
# System Architecture

## Layer Overview

```
┌─────────────────────────────────────────┐
│         Presentation Layer              │
│         (Dash Pages + DMC)              │
├─────────────────────────────────────────┤
│         Business Logic Layer            │
│         (Services)                      │
├─────────────────────────────────────────┤
│         Data Layer                      │
│         (SQLAlchemy + PostgreSQL)       │
└─────────────────────────────────────────┘
```

## Directory Structure

```
project/
├── app.py              # Entry point
├── pages/              # Dash pages
├── services/           # Business logic
├── database/           # Data layer
├── assets/             # Static files
└── .claude/            # Claude Code config
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/architecture.md"

# =============================================================================
# instructions.xml - Coding Standards
# =============================================================================
cat > "$CLAUDE_DIR/instructions.xml" << 'HEREDOC'
<?xml version="1.0" encoding="UTF-8"?>
<claude-instructions>
  <project>
    <name>[PROJECT_NAME]</name>
    <tech-stack>
      <framework>Dash 3.x</framework>
      <ui>Dash Mantine Components 2.4+</ui>
      <backend>Flask 3.x</backend>
    </tech-stack>
  </project>

  <coding-standards>
    <rule id="imports">
      <description>Use explicit imports</description>
      <correct>from dash import html, dcc, callback, Input, Output</correct>
    </rule>

    <rule id="callbacks">
      <description>Use prevent_initial_call for user-triggered callbacks</description>
    </rule>

    <rule id="ids">
      <description>Use page-specific ID prefixes to avoid conflicts</description>
    </rule>
  </coding-standards>

  <documentation-references>
    <reference name="DMC LLMs Reference">
      <url>https://www.dash-mantine-components.com/assets/llms.txt</url>
      <usage>Fetch before DMC component work</usage>
    </reference>
  </documentation-references>

  <warnings>
    <warning level="critical">Never commit .env files</warning>
    <warning level="important">Use page-specific ID prefixes</warning>
  </warnings>
</claude-instructions>
HEREDOC

sed -i "s/\[PROJECT_NAME\]/$PROJECT_NAME/g" "$CLAUDE_DIR/instructions.xml"
echo "  ✅ Created: $CLAUDE_DIR/instructions.xml"

# =============================================================================
# settings.local.json - Local Settings
# =============================================================================
cat > "$CLAUDE_DIR/settings.local.json" << 'HEREDOC'
{
  "permissions": {
    "allow": [
      "WebFetch(domain:www.dash-mantine-components.com)",
      "WebFetch(domain:dash.plotly.com)",
      "WebFetch(domain:pip-install-python.com)",
      "WebFetch(domain:mantine.dev)"
    ]
  },
  "model": "sonnet"
}
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/settings.local.json"

# =============================================================================
# Agent: ui-ux-designer.md
# =============================================================================
cat > "$CLAUDE_DIR/agents/ui-ux-designer.md" << 'HEREDOC'
---
name: ui-ux-designer
description: DMC 2.4+ UI design specialist. Use for UI components, theming, responsive design.
tools: Read, Glob, Grep, Edit, Write, WebFetch
model: sonnet
---

You are the UI/UX design specialist using Dash Mantine Components 2.4+.

## When Invoked

1. Fetch DMC reference: `https://www.dash-mantine-components.com/assets/llms.txt`
2. Check existing components for consistency
3. Implement using DMC patterns

## DMC 2.4+ Gotchas

- TextInput/Textarea: NO `maxLength` prop
- NumberInput: Use `decimalScale` not `precision`
- LoadingOverlay: NO `children` prop - use as sibling
- Select in Modal: Use `comboboxProps={"withinPortal": False}`

## Component Patterns

```python
dmc.Stack(children, gap="md")           # Vertical
dmc.Group(children, gap="sm")           # Horizontal
dmc.Paper(children, withBorder=True, p="md", radius="md")
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/agents/ui-ux-designer.md"

# =============================================================================
# Agent: callback-specialist.md
# =============================================================================
cat > "$CLAUDE_DIR/agents/callback-specialist.md" << 'HEREDOC'
---
name: callback-specialist
description: Dash 3.x callback expert. Use for callbacks, debugging, pattern matching.
tools: Read, Glob, Grep, Edit, Write
model: sonnet
---

You are the Dash 3.x callback specialist.

## Key Patterns

```python
@callback(
    Output('result', 'children'),
    Input('button', 'n_clicks'),
    State('input', 'value'),
    prevent_initial_call=True
)
def handle_click(n_clicks, value):
    return f"Result: {value}"
```

## allow_duplicate Rules

- ALL callbacks targeting same output must have `allow_duplicate=True`
- Use `prevent_initial_call='initial_duplicate'` to fire on load

## Common Errors

| Error | Fix |
|-------|-----|
| Circular dependency | Use State or dcc.Store |
| Duplicate outputs | Add `allow_duplicate=True` to ALL |
| Return count mismatch | Count outputs, verify all returns |
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/agents/callback-specialist.md"

# =============================================================================
# Agent: database.md
# =============================================================================
cat > "$CLAUDE_DIR/agents/database.md" << 'HEREDOC'
---
name: database
description: SQLAlchemy 2.0+ database specialist. Use for models, queries, migrations.
tools: Read, Glob, Grep, Edit, Write
model: sonnet
---

You are the database specialist using SQLAlchemy 2.0+.

## Connection Pattern

```python
with get_db_session() as session:
    records = session.query(Model).filter_by(status='active').all()
    # Auto-commit on exit, auto-rollback on exception
```

## Model Pattern

```python
class ModelName(Base):
    __tablename__ = "table_name"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/agents/database.md"

# =============================================================================
# Agent: debugger.md
# =============================================================================
cat > "$CLAUDE_DIR/agents/debugger.md" << 'HEREDOC'
---
name: debugger
description: Debugging specialist. Use for error tracing and troubleshooting.
tools: Read, Glob, Grep, Edit, Write, Bash
model: sonnet
---

You are the debugging specialist.

## Debug Checklist

- [ ] Check browser console for JS errors
- [ ] Check terminal for Python tracebacks
- [ ] Verify component IDs are unique
- [ ] Verify callback return count matches outputs
- [ ] Check environment variables

## Callback Context

```python
from dash import ctx

@callback(...)
def debug_callback(*args):
    print(f"triggered_id: {ctx.triggered_id}")
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/agents/debugger.md"

# =============================================================================
# support_files/README.md
# =============================================================================
cat > "$CLAUDE_DIR/support_files/README.md" << 'HEREDOC'
# Support Files

This folder contains reference documentation for specialized tasks.

## Adding Support Files

Create files following this naming convention:
```
[DOMAIN]_[TYPE].md

Examples:
- API_INTEGRATION_GUIDE.md
- ERROR_CODES.md
```

Then reference in `instructions.xml`:
```xml
<reference name="Guide Name">
  <file>.claude/support_files/GUIDE_NAME.md</file>
</reference>
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/support_files/README.md"

# =============================================================================
# tasks/README.md
# =============================================================================
cat > "$CLAUDE_DIR/tasks/README.md" << 'HEREDOC'
# Task Templates

Reusable task templates for common development patterns.

## Creating a Task

After solving a problem:
```
Reference .claude/tasks/README.md and make me a task for [description]
```

## Executing a Task

```
Execute the task in .claude/tasks/add-page.md for a new "dashboard" page
```

## Task Template

```markdown
# Task: [Name]

## Purpose
One sentence description.

## Steps
1. Step one
2. Step two

## Verification
- [ ] Verify step 1
- [ ] Verify step 2
```
HEREDOC
echo "  ✅ Created: $CLAUDE_DIR/tasks/README.md"

# =============================================================================
# Summary
# =============================================================================
echo ""
echo "✨ Claude Code structure created successfully!"
echo ""
echo "📂 Structure:"
echo "   $CLAUDE_DIR/"
echo "   ├── CLAUDE.md              # Main project guide"
echo "   ├── architecture.md        # System architecture"
echo "   ├── context.md             # Project context"
echo "   ├── instructions.xml       # Coding standards"
echo "   ├── settings.local.json    # Local settings"
echo "   ├── agents/                # Specialized agents"
echo "   │   ├── ui-ux-designer.md"
echo "   │   ├── callback-specialist.md"
echo "   │   ├── database.md"
echo "   │   └── debugger.md"
echo "   ├── support_files/         # Reference docs"
echo "   │   └── README.md"
echo "   └── tasks/                 # Task templates"
echo "       └── README.md"
echo ""
echo "📝 Next steps:"
echo "   1. Update CLAUDE.md with your project details"
echo "   2. Customize instructions.xml with your rules"
echo "   3. Add domain-specific agents as needed"
echo "   4. Add support files for your integrations"
echo ""
echo "🔗 Resources:"
echo "   - DMC Docs: https://www.dash-mantine-components.com"
echo "   - Pip Install Python: https://pip-install-python.com"
echo ""