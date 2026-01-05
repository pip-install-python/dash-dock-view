# Dash Dock Layout - Comprehensive Support Document

## Table of Contents
1. [Project Overview](#project-overview)
2. [Current State Analysis](#current-state-analysis)
3. [API Key Removal Implementation](#api-key-removal-implementation)
4. [Dash 3.0 Compatibility Updates](#dash-30-compatibility-updates)
5. [Enhanced Dockview Integration](#enhanced-dockview-integration)
6. [Project Structure Improvements](#project-structure-improvements)
7. [Best Practices & Recommendations](#best-practices--recommendations)
8. [Implementation Checklist](#implementation-checklist)

---

## Project Overview

### Description
`dash_dock_layout` is a Dash component that wraps the [dockview-core](https://github.com/mathuo/dockview) library (v3.1.1), providing a flexible window docking system for Dash applications. It allows users to create, resize, and rearrange panels in a window manager style interface.

### Current Version
- Package Version: 0.0.1
- Dockview-core: ^3.1.1
- React: ^18.3.1

### Key Dependencies
| Package | Version | Purpose |
|---------|---------|---------|
| dockview-core | ^3.1.1 | Core docking functionality |
| ramda | ^0.26.1 | Functional utilities (may be removable) |
| react | ^18.3.1 | React framework |
| dash | >=2.0.0 | Dash framework |

---

## Current State Analysis

### Strengths
1. **Solid Foundation**: Uses dockview-core, a well-maintained, zero-dependency library
2. **Dash 2/3 Compatibility**: Includes `dash3.js` utility for compatibility with both versions
3. **Multi-Language Support**: Auto-generated wrappers for Python, R, and Julia
4. **Theme Support**: Light and dark themes via CSS variables
5. **Layout Persistence**: Supports saving/loading layouts via JSON serialization

### Issues Identified

#### 1. API Key Restriction System
**Location**: `src/lib/components/DashDockLayout.react.js` and `src/lib/utils/apiClient.js`

**Problems**:
- External API dependency (`geomapindex.com`) creates reliability issues
- Client-side restriction enforcement (easily bypassed)
- Limits free version to 2 panels
- Disables floating groups and layout editing in free version
- Adds network latency on component mount

#### 2. Dash 3.0 Compatibility Issues
**Current Issues**:
- Uses `defaultProps` (deprecated in React 18.3)
- Uses `loading_state` prop (replaced in Dash 3.0)
- Hook usage within `getLoadingState` may cause issues outside component context

#### 3. Missing Dockview Features
The current implementation only exposes a fraction of dockview's capabilities:
- No splitview/gridview/paneview components
- Limited panel configuration options
- No floating group API exposure
- No popout window support
- Limited event exposure
- No programmatic panel manipulation from Python

#### 4. Project Structure Issues
- Empty LICENSE file
- Missing proper documentation
- `ramda` dependency may be unused
- No TypeScript definitions

---

## API Key Removal Implementation

### Files to Modify

#### 1. Remove `apiClient.js`
**Path**: `src/lib/utils/apiClient.js`
**Action**: Delete entirely or keep as optional utility

#### 2. Update `DashDockLayout.react.js`
**Path**: `src/lib/components/DashDockLayout.react.js`

**Changes Required**:

```javascript
// BEFORE (lines 4-6, 16, 24-25)
import { validateApiKey } from '../utils/apiClient';
// ...
apiKey,
// ...
const [isPro, setIsPro] = useState(false);
const [validationMessage, setValidationMessage] = useState('');

// AFTER - Remove imports and state for API validation
// Remove the validateApiKey import
// Remove apiKey from props destructuring
// Remove isPro and validationMessage state
```

**Remove API validation useEffect** (lines 110-125):
```javascript
// DELETE THIS ENTIRE BLOCK
useEffect(() => {
    const verifyApiKey = async () => {
        if (!apiKey) {
            setIsPro(false);
            setValidationMessage('Free version - limited to 2 panels');
            return;
        }
        const result = await validateApiKey(apiKey, 'DashDockLayout', dockviewApi?.panels?.length || 0);
        setIsPro(result.valid);
        setValidationMessage(result.message);
    };
    verifyApiKey();
}, [apiKey, dockviewApi?.panels?.length]);
```

**Update Dockview options** (lines 54-64):
```javascript
// BEFORE
options: {
    rootGrid: {
        orientation: 'horizontal',
        proportionalLayout: true,
        locked: !isPro  // REMOVE THIS RESTRICTION
    },
    hideBorders: false,
    disableFloatingGroups: !isPro,  // REMOVE THIS RESTRICTION
    debug: false,
    splitPanels: true
}

// AFTER - Full functionality enabled
options: {
    rootGrid: {
        orientation: 'horizontal',
        proportionalLayout: true,
        locked: false
    },
    hideBorders: false,
    disableFloatingGroups: false,
    debug: false,
    splitPanels: true
}
```

**Update handleAddPanel** (lines 127-141):
```javascript
// BEFORE
const handleAddPanel = React.useCallback(() => {
    if (!dockviewApi) return;
    if (!isPro && dockviewApi.panels.length >= 2) {
        alert('Please upgrade to Pro version to add more panels');
        return;
    }
    // ...
}, [dockviewApi, isPro]);

// AFTER - No restrictions
const handleAddPanel = React.useCallback(() => {
    if (!dockviewApi) return;
    const panelId = `panel-${Date.now()}`;
    dockviewApi.addPanel({
        id: panelId,
        component: 'default',
        title: `Panel ${dockviewApi.panels.length + 1}`
    });
}, [dockviewApi]);
```

**Update render JSX** (lines 143-169):
```javascript
// BEFORE
<button
    onClick={handleAddPanel}
    disabled={!isPro && dockviewApi?.panels?.length >= 2}
>
    Add Panel
</button>
<span style={{ color: isPro ? '#4CAF50' : '#666' }}>
    {validationMessage}
</span>

// AFTER - Remove restriction UI
<button onClick={handleAddPanel}>
    Add Panel
</button>
```

**Update PropTypes** (lines 180-238):
```javascript
// REMOVE these from PropTypes:
/**
 * API key for pro features
 */
apiKey: PropTypes.string,
```

**Update defaultProps** (lines 172-178):
```javascript
// REMOVE apiKey from defaultProps:
DashDockLayout.defaultProps = {
    theme: 'dockview-theme-light',
    panels: [],
    layout: null,
    loading_state: null,
};
```

### Complete Refactored Component

See the implementation section below for the complete refactored component code.

---

## Dash 3.0 Compatibility Updates

### 1. Replace defaultProps with JavaScript Default Parameters

**Current Pattern (Deprecated)**:
```javascript
DashDockLayout.defaultProps = {
    theme: 'dockview-theme-light',
    panels: [],
    layout: null,
};
```

**Dash 3.0 Compatible Pattern**:
```javascript
const DashDockLayout = ({
    id,
    setProps,
    panels = [],
    layout = null,
    theme = 'dockview-theme-light',
    // other props with defaults
}) => {
    // component implementation
};
```

### 2. Update loading_state Handling

**Current Pattern (Deprecated)**:
```javascript
loading_state: PropTypes.shape({
    is_loading: PropTypes.bool,
    prop_name: PropTypes.string,
    component_name: PropTypes.string,
}),
```

**Dash 3.0 Pattern**:
```javascript
// In dash3.js - update getLoadingState
export const getLoadingState = () => {
    if (window?.dash_component_api) {
        const ctx = window.dash_component_api.useDashContext();
        return ctx.useLoading();
    }
    return false;
};
```

### 3. Add Persistence Support for Dash 3.0

**Update dash3.js**:
```javascript
export const setPersistence = (Component, props = ["value"]) => {
    const persistence = { persisted_props: props, persistence_type: "local" };
    if (parseFloat(React.version.substring(0, React.version.lastIndexOf('.'))) < 18.3) {
        Component.defaultProps = {
            ...Component.defaultProps,
            ...persistence
        };
    } else {
        Component.dashPersistence = persistence;
    }
};
```

### 4. Update Component for Both Dash 2 and 3 Compatibility

```javascript
// At the end of component file
if (parseFloat(React.version.substring(0, React.version.lastIndexOf('.'))) < 18.3) {
    DashDockLayout.defaultProps = {
        theme: 'dockview-theme-light',
        panels: [],
        layout: null,
    };
}

// For persistence props
if (parseFloat(React.version.substring(0, React.version.lastIndexOf('.'))) >= 18.3) {
    DashDockLayout.dashPersistence = {
        persisted_props: ['layout', 'activePanel'],
        persistence_type: 'local'
    };
}
```

---

## Enhanced Dockview Integration

### Additional Features to Expose

Based on dockview's full capabilities, consider adding these features:

### 1. Additional Props

```javascript
DashDockLayout.propTypes = {
    // Existing props...

    // New configuration props
    orientation: PropTypes.oneOf(['horizontal', 'vertical']),
    proportionalLayout: PropTypes.bool,
    locked: PropTypes.bool,
    hideBorders: PropTypes.bool,
    disableFloatingGroups: PropTypes.bool,
    enablePopoutGroups: PropTypes.bool,
    floatingGroupBounds: PropTypes.oneOf(['boundedWithinViewport', 'maximized']),

    // Panel management
    panelCount: PropTypes.number,  // Read-only: current panel count
    groupCount: PropTypes.number,  // Read-only: current group count
    floatingGroups: PropTypes.array,  // Read-only: floating group info

    // Actions (from Python callbacks)
    addPanelAction: PropTypes.object,
    removePanelAction: PropTypes.string,  // Panel ID to remove
    focusPanelAction: PropTypes.string,   // Panel ID to focus
    movePanelAction: PropTypes.object,    // {panelId, targetGroupId, position}

    // Events
    onPanelClose: PropTypes.string,    // ID of closed panel
    onGroupChange: PropTypes.object,   // Group change event data
    onDragStart: PropTypes.object,
    onDragEnd: PropTypes.object,
};
```

### 2. Enhanced Event Callbacks

```javascript
// In useEffect, add more event listeners
dockview.onDidAddPanel((event) => {
    if (setProps) {
        setProps({
            panelCount: dockview.panels.length,
            lastAddedPanel: event.panel.id
        });
    }
});

dockview.onDidRemovePanel((event) => {
    if (setProps) {
        setProps({
            panelCount: dockview.panels.length,
            onPanelClose: event.panel.id
        });
    }
});

dockview.onDidAddGroup((event) => {
    if (setProps) {
        setProps({ groupCount: dockview.groups.length });
    }
});

dockview.onWillDragPanel((event) => {
    if (setProps) {
        setProps({ onDragStart: { panelId: event.panel.id } });
    }
});
```

### 3. Programmatic Panel Control from Python

Add action props that trigger when updated:

```javascript
// Watch for action props changes
useEffect(() => {
    if (addPanelAction && dockviewApi) {
        dockviewApi.addPanel({
            id: addPanelAction.id || `panel-${Date.now()}`,
            component: 'default',
            title: addPanelAction.title || 'New Panel',
            params: addPanelAction.params
        });
        // Clear the action
        if (setProps) setProps({ addPanelAction: null });
    }
}, [addPanelAction, dockviewApi, setProps]);

useEffect(() => {
    if (removePanelAction && dockviewApi) {
        const panel = dockviewApi.getPanel(removePanelAction);
        if (panel) {
            panel.api.close();
        }
        if (setProps) setProps({ removePanelAction: null });
    }
}, [removePanelAction, dockviewApi, setProps]);
```

### 4. Custom Panel Renderers

Allow custom component types for different panel content:

```javascript
const DashDockLayout = (props) => {
    const { panels, customComponents = {} } = props;

    // In Dockview initialization
    const dockview = new Dockview(containerRef.current, {
        components: {
            default: (params) => createDefaultPanel(params),
            graph: (params) => createGraphPanel(params),
            table: (params) => createTablePanel(params),
            ...customComponents
        },
        // ...
    });
};
```

---

## Project Structure Improvements

### Recommended File Structure

```
dash_dock_layout/
├── package.json                    # Update license, version
├── package-info.json
├── setup.py                        # Update classifiers, metadata
├── pyproject.toml                  # Add for modern Python packaging
├── README.md                       # Comprehensive documentation
├── LICENSE                         # Add MIT license content
├── CHANGELOG.md                    # Version history
│
├── src/
│   └── lib/
│       ├── index.js
│       ├── components/
│       │   ├── DashDockLayout.react.js
│       │   ├── DashSplitView.react.js    # New component
│       │   └── DashGridView.react.js     # New component
│       ├── utils/
│       │   ├── dash3.js
│       │   ├── panelFactory.js           # Panel creation utilities
│       │   └── layoutHelpers.js          # Layout manipulation helpers
│       └── types/
│           └── dash.js
│
├── dash_dock_layout/               # Python package
│   ├── __init__.py
│   ├── _imports_.py
│   ├── DashDockLayout.py
│   └── *.min.js, *.map
│
├── assets/
│   ├── style.css
│   └── themes/
│       ├── light.css
│       ├── dark.css
│       └── custom.css
│
├── tests/
│   ├── test_layout.py
│   ├── test_panels.py
│   └── test_persistence.py
│
├── examples/
│   ├── basic_usage.py
│   ├── multi_panel.py
│   ├── persistent_layout.py
│   └── custom_themes.py
│
└── docs/
    ├── getting-started.md
    ├── api-reference.md
    └── examples.md
```

### Package.json Updates

```json
{
  "name": "dash_dock_layout",
  "version": "0.1.0",
  "description": "A flexible docking panel system for Dash applications based on dockview",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/yourusername/dash_dock_layout"
  },
  "keywords": [
    "dash",
    "plotly",
    "dockview",
    "layout",
    "panels",
    "docking"
  ],
  "dependencies": {
    "dockview-core": "^3.1.1"
  }
}
```

### Setup.py / pyproject.toml Updates

```python
# pyproject.toml (recommended for modern Python)
[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "dash-dock-layout"
version = "0.1.0"
description = "A flexible docking panel system for Dash applications"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.8"
dependencies = [
    "dash>=2.0.0"
]
classifiers = [
    "Development Status :: 4 - Beta",
    "Framework :: Dash",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

[project.urls]
Homepage = "https://github.com/yourusername/dash_dock_layout"
Documentation = "https://github.com/yourusername/dash_dock_layout#readme"
```

---

## Best Practices & Recommendations

### 1. Remove Unused Dependencies

Check if `ramda` is actually used:
```bash
grep -r "ramda\|import R\|from 'ramda'" src/
```
If not used, remove from `package.json`.

### 2. Add Proper Error Boundaries

```javascript
import React from 'react';

class DockviewErrorBoundary extends React.Component {
    constructor(props) {
        super(props);
        this.state = { hasError: false, error: null };
    }

    static getDerivedStateFromError(error) {
        return { hasError: true, error };
    }

    componentDidCatch(error, errorInfo) {
        console.error('Dockview Error:', error, errorInfo);
    }

    render() {
        if (this.state.hasError) {
            return (
                <div style={{ padding: '20px', color: 'red' }}>
                    <h3>Layout Error</h3>
                    <p>{this.state.error?.message}</p>
                    <button onClick={() => this.setState({ hasError: false })}>
                        Retry
                    </button>
                </div>
            );
        }
        return this.props.children;
    }
}
```

### 3. Memory Management

Ensure proper cleanup in useEffect:

```javascript
useEffect(() => {
    if (!containerRef.current) return;

    const dockview = new Dockview(containerRef.current, options);
    setDockviewApi(dockview);

    // Store disposables for cleanup
    const disposables = [
        dockview.onDidLayoutChange(handleLayoutChange),
        dockview.onDidActivePanelChange(handleActivePanelChange),
        dockview.onDidAddPanel(handleAddPanel),
        dockview.onDidRemovePanel(handleRemovePanel),
    ];

    return () => {
        disposables.forEach(d => d.dispose());
        dockview.dispose();
        setDockviewApi(null);
    };
}, [/* dependencies */]);
```

### 4. Performance Optimization

```javascript
// Memoize panel configurations
const memoizedPanels = useMemo(() =>
    panels.map(panel => ({
        ...panel,
        id: panel.id || `panel-${Math.random().toString(36).substr(2, 9)}`
    })),
    [panels]
);

// Debounce layout change callbacks
const debouncedLayoutChange = useCallback(
    debounce((layout) => {
        if (setProps) setProps({ layout });
    }, 250),
    [setProps]
);
```

### 5. Accessibility Improvements

```javascript
// Add ARIA attributes to panels
const createPanelElement = (params) => {
    const element = document.createElement('div');
    element.setAttribute('role', 'tabpanel');
    element.setAttribute('aria-label', params.params?.title || 'Panel');
    element.setAttribute('tabindex', '0');
    // ...
    return element;
};
```

### 6. CSS Variable Theming

Expand theme variables in `style.css`:

```css
:root {
    /* Core colors */
    --ddl-primary-color: #0066b5;
    --ddl-background-color: #ffffff;
    --ddl-surface-color: #f5f5f5;
    --ddl-text-color: #333333;
    --ddl-border-color: #e0e0e0;

    /* Panel specific */
    --ddl-panel-header-height: 35px;
    --ddl-panel-padding: 1rem;

    /* States */
    --ddl-hover-color: rgba(0, 102, 181, 0.1);
    --ddl-active-color: rgba(0, 102, 181, 0.2);
    --ddl-drag-overlay-color: rgba(0, 102, 181, 0.3);

    /* Animations */
    --ddl-transition-duration: 150ms;
    --ddl-transition-timing: ease-in-out;
}

[data-theme="dark"] {
    --ddl-background-color: #1e1e1e;
    --ddl-surface-color: #2d2d2d;
    --ddl-text-color: #cccccc;
    --ddl-border-color: #454545;
}
```

---

## Implementation Checklist

### Phase 1: API Key Removal (Priority: High)
- [ ] Delete `src/lib/utils/apiClient.js`
- [ ] Remove `apiKey` prop from component
- [ ] Remove `isPro` and `validationMessage` state
- [ ] Remove API validation useEffect
- [ ] Update Dockview options (unlock layout, enable floating groups)
- [ ] Remove panel count restrictions
- [ ] Update PropTypes and defaultProps
- [ ] Update usage.py example
- [ ] Rebuild component (`npm run build`)
- [ ] Test all functionality works without restrictions

### Phase 2: Dash 3.0 Compatibility (Priority: High)
- [ ] Replace `defaultProps` with JavaScript default parameters
- [ ] Update `loading_state` handling with Dash 3 API
- [ ] Add `dashPersistence` for persistence props
- [ ] Update `dash3.js` utilities
- [ ] Test with Dash 2.x and Dash 3.x
- [ ] Update version requirement in setup.py if needed

### Phase 3: Enhanced Features (Priority: Medium)
- [ ] Add new configuration props (orientation, locked, hideBorders, etc.)
- [ ] Expose additional dockview events to Dash
- [ ] Add programmatic panel control (add/remove/focus actions)
- [ ] Implement panel count and group count read-only props
- [ ] Add floating group support props
- [ ] Create additional panel renderer types

### Phase 4: Project Structure (Priority: Medium)
- [ ] Add MIT LICENSE content
- [ ] Update package.json metadata
- [ ] Create pyproject.toml
- [ ] Remove unused dependencies (ramda if not used)
- [ ] Add comprehensive README.md
- [ ] Create CHANGELOG.md
- [ ] Add example files

### Phase 5: Quality & Testing (Priority: Low)
- [ ] Add error boundary component
- [ ] Improve memory management
- [ ] Add performance optimizations (memoization, debouncing)
- [ ] Add accessibility attributes
- [ ] Expand CSS theming variables
- [ ] Add comprehensive tests
- [ ] Create documentation

---

## Quick Start After Changes

After implementing the API key removal:

```python
from dash import Dash, html, dcc
import dash_dock_layout

app = Dash(__name__)

app.layout = html.Div([
    dash_dock_layout.DashDockLayout(
        id='dock',
        theme='dockview-theme-light',
        panels=[
            {
                'id': 'panel1',
                'title': 'Panel 1',
                'children': html.Div('Content 1')
            },
            {
                'id': 'panel2',
                'title': 'Panel 2',
                'children': html.Div('Content 2')
            },
            {
                'id': 'panel3',
                'title': 'Panel 3',  # Now works - no 2 panel limit!
                'children': html.Div('Content 3')
            }
        ]
    )
], style={'height': '100vh'})

if __name__ == '__main__':
    app.run(debug=True)
```

---

## Resources

- [Dockview Documentation](https://dockview.dev/)
- [Dockview GitHub](https://github.com/mathuo/dockview)
- [Dash 3.0 Migration Guide](https://dash.plotly.com/dash-3-migration)
- [Dash Component Development](https://dash.plotly.com/plugins)
- [Dash Hooks API](https://dash.plotly.com/writing-plugins)

---

*Document generated: 2026-01-03*
*For dash_dock_layout v0.0.1 → v0.1.0 migration*