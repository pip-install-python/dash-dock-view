# dash-dock-view Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Python (Dash) Layer                         │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  dash_dock_view/                                         │   │
│  │  ├── DashDockLayout.py  (Auto-generated wrapper)        │   │
│  │  ├── DashGridLayout.py                                   │   │
│  │  ├── DashSplitLayout.py                                  │   │
│  │  └── DashPaneLayout.py                                   │   │
│  └─────────────────────────────────────────────────────────┘   │
├─────────────────────────────────────────────────────────────────┤
│                     JavaScript (React) Layer                    │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  src/lib/components/                                     │   │
│  │  ├── DashDockLayout.react.js   ──────┐                  │   │
│  │  ├── DashGridLayout.react.js    ─────┤                  │   │
│  │  ├── DashSplitLayout.react.js   ─────┤  Webpack bundle  │   │
│  │  └── DashPaneLayout.react.js    ─────┘        ↓         │   │
│  │                                    dash_dock_view.min.js │   │
│  └─────────────────────────────────────────────────────────┘   │
├─────────────────────────────────────────────────────────────────┤
│                     dockview-core Library                       │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  DockviewComponent   GridviewComponent                   │   │
│  │  SplitviewComponent  PaneviewComponent                   │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Initialization Flow

```
User Code                 Dash Framework              React Component
    │                          │                            │
    ├─ DashDockLayout(...) ───►│                            │
    │                          ├─ Serialize props ─────────►│
    │                          │                            ├─ Create dockview
    │                          │                            ├─ Add panels
    │                          │                            ├─ Render children
    │                          │◄─────── layout, panelCount │
    │                          │                            │
```

### 2. Callback Flow (e.g., activatePanelTrigger)

```
User Callback              Dash Framework              React Component
    │                          │                            │
    ├─ return {panelId, ts} ──►│                            │
    │                          ├─ Update props ────────────►│
    │                          │                            ├─ useEffect detects
    │                          │                            ├─ panel.api.setActive()
    │                          │◄── setProps({activePanel}) │
    │                          │                            │
```

## Component Lifecycle

### DashDockLayout

```javascript
// 1. Mount: Create dockview instance
useEffect(() => {
    dockviewRef.current = new DockviewComponent(containerRef.current, {...});
    // Add initial panels
    panels.forEach(panel => addPanel(panel));
}, []);

// 2. Update: Handle prop changes
useEffect(() => {
    if (dockviewRef.current) {
        dockviewRef.current.setLocked(locked);
    }
}, [locked]);

// 3. Triggers: Handle action props
useEffect(() => {
    if (activatePanelTrigger) {
        const panel = dockviewRef.current.panels.find(...);
        panel?.api.setActive();
    }
}, [activatePanelTrigger]);

// 4. Unmount: Cleanup
useEffect(() => {
    return () => dockviewRef.current?.dispose();
}, []);
```

## Panel Position System

Panels are created in priority order and grouped by position:

```
Position Order: left → top → center → bottom → right

left-1  ┌─────────────────────────────────────┐
left-2  │     top-1    │    top-2             │
(tabs)  ├──────────────┼──────────────────────┤
        │              │                      │
        │  center-1    │     right-1          │
        │  center-2    │     right-2          │
        │  (tabs)      │     (tabs)           │
        ├──────────────┴──────────────────────┤
        │   bottom-1   │   bottom-2           │
        │              │   (tabs)             │
        └─────────────────────────────────────┘
```

## State Management

### Internal State (React refs)

```javascript
const dockviewRef = useRef(null);      // Dockview instance
const panelContentsRef = useRef({});   // Panel content cache
const collapsedGroupsRef = useRef({}); // Collapsed state tracking
```

### External State (Dash props)

```javascript
// Read-only outputs (updated via setProps)
activePanel, layout, panelCount, panelAdded, panelRemoved

// Action triggers (set by callbacks)
loadLayoutTrigger, addPanelTrigger, removePanelTrigger,
clearTrigger, activatePanelTrigger
```

## Build Pipeline

```
                   Source Files                    Build Steps                    Output
                        │                              │                            │
src/lib/components/*.js ├──► Webpack ─────────────────►│ dash_dock_view.min.js     │
                        │    (babel-loader)            │ dash_dock_view.min.js.map │
                        │                              │                            │
                        ├──► dash-generate-components ►│ dash_dock_view/*.py       │
                        │    (PropTypes → Python)      │ metadata.json             │
                        │                              │                            │
setup.py + MANIFEST.in  ├──► python setup.py sdist ───►│ dist/*.tar.gz             │
                        │    python setup.py bdist     │ dist/*.whl                │
```

## Theme Architecture

### CSS Class Hierarchy

```css
.dockview-theme-dark                    /* Root theme class */
├── .dv-dockview                        /* Main container */
│   ├── .dv-splitview-view              /* Split pane */
│   │   └── .dv-groupview               /* Panel group */
│   │       ├── .dv-tabs-container      /* Tab bar */
│   │       │   └── .dv-tab             /* Individual tab */
│   │       └── .dv-content-container   /* Content area */
│   └── .dv-sash                        /* Resize handle */
└── .dv-floating-container              /* Floating panels */
```

### Liquid Glass Effect

```css
.dockview-theme-liquid-glass-dark {
    /* Base transparency */
    --dv-background-color: rgba(30, 30, 46, 0.7);

    /* Glassmorphism effect on containers */
    .dv-groupview {
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        background: rgba(30, 30, 46, 0.6);
        border-radius: 12px;
    }
}
```

## Error Handling

### Component Errors

```javascript
try {
    dockviewRef.current.addPanel({...});
} catch (e) {
    console.error('[DashDockLayout] Failed to add panel:', e);
}
```

### ID Mismatch Detection

```javascript
const childElement = document.getElementById(panelId);
if (!childElement) {
    console.warn(`[DashDockLayout] No child found with id="${panelId}"`);
}
```