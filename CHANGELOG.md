# Changelog

All notable changes to `dash-dock-view` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2025-01-04

### Changed
- **Package Renamed**: `dash-dock-layout` is now `dash-dock-view`
- **Python Package**: Import as `from dash_dock_view import DashDockLayout`
- **Production Ready**: First stable release

### Migration from dash-dock-layout
Replace imports in your code:
```python
# Old
from dash_dock_layout import DashDockLayout

# New
from dash_dock_view import DashDockLayout
```

---

## [0.0.7] - 2025-01-04

### Removed

#### Vertical Tabs CSS Hack
- **Removed CSS-based vertical tabs** - The `writing-mode: vertical-rl` and `transform: rotate(180deg)` approach was causing drag-drop coordinate mismatches
- Left-positioned panels now use standard horizontal tabs (same as all other positions)
- This fixes drag-drop functionality which was broken with the CSS transform approach

### Fixed
- **Drag-drop now works correctly** for all panel positions (left, right, top, bottom, center)
- Tabs can be dragged between any groups without coordinate system conflicts

### Technical Details
- Dockview-core does not natively support vertical tabs (hardcoded for horizontal)
- CSS transforms only affect visual appearance, not the internal coordinate system
- Removing the hack allows dockview's native drag-drop to work as intended

---

## [0.0.6] - 2025-01-04

### Added

#### Toggle Collapse Behavior (FlexLayout Parity)
- **Click-to-toggle** - Collapsed panels now toggle: click tab to expand, click same tab again to collapse
- Matches FlexLayout "border" behavior from dash-dock
- State tracking via `collapsibleGroupsRef` and `expandedGroupsRef`

#### Enhanced Drop Zone Indicators
- **Improved visual feedback** - Better visibility when dragging tabs to edges for snapping
- Drop zones now show dashed borders with theme-aware highlighting
- Liquid Glass themes get backdrop blur on drop targets
- Group outline highlight during drag operations

### Fixed
- Collapsed panels now properly re-collapse when expanded tab is clicked again
- Previously, panels would only expand but never collapse back

### Technical Details
- `collapsibleGroupsRef` tracks groups that can toggle collapse
- `expandedGroupsRef` tracks currently expanded state of collapsible groups
- `onDidActivePanelChange` now implements toggle logic instead of expand-only
- Drop zone CSS classes: `.dv-drop-target-*`, `.dv-overlay-drop-target`

---

## [0.0.5] - 2025-01-04

### Added

#### Vertical Tabs for Left Sidebar
- **Rotated 90-degree tabs** - Left-positioned panel groups now display tabs vertically
- Text is rotated using CSS `writing-mode: vertical-rl` with `transform: rotate(180deg)`
- Groups marked with `.dv-vertical-tabs` class automatically

#### Collapsed Panels
- **`collapsed` panel property** - Start a panel group collapsed (showing only tab header)
- Clicking a collapsed tab automatically expands the panel
- Bottom panels use ~35px collapsed height
- Groups marked with `.dv-group-collapsed` class when collapsed
- Expand arrow indicator on collapsed panels

#### Demo Application Updates
- **Panel Positioning** - Updated demo showcasing:
  - Vertical tabs on left sidebar (Build + Batch AI)
  - Collapsed bottom panel (Console + Export) that expands on tab click
  - All features working together with `hideCloseButtons=True`
- Removed dynamic "Show Console/Export" buttons - panels render by default

### Technical Details
- Group CSS classes applied after panel creation via `setTimeout()`
- Collapsed state tracked in `collapsedGroupsRef` for expand-on-click behavior
- `onDidActivePanelChange` listener expands collapsed groups when tab clicked
- Panel size restored from config or defaults to 200px on expand

---

## [0.0.4] - 2025-01-04

### Added

#### Hide Close Buttons
- **`hideCloseButtons` prop** - Hide close (X) buttons on all tabs, preventing users from closing panels
- Users can still drag, drop, and rearrange tabs but cannot remove them
- CSS-based implementation using `.dv-hide-all-close-buttons` class

#### Enhanced addPanelTrigger
- **`position` support** - Add panels relative to existing panels with positioning
  - `position: {referencePanel: 'panel-id', direction: 'below'|'above'|'left'|'right'|'within'}`
  - `direction: 'within'` adds as a tab in the same group
- **`size` support** - Set initial size when adding panels dynamically

#### Demo Application
- **Updated Panel Positioning** - Now demonstrates:
  - `hideCloseButtons=True` to prevent tab closing
  - Dynamic bottom panels added via "Show Console" / "Show Export" buttons
  - Collapsible bottom area (panels not shown until explicitly added)

### Technical Details
- Close button hiding uses CSS selectors targeting `.dv-default-tab-action` elements
- Dynamic panel positioning uses dockview's `position` option with `referencePanel` and `direction`
- Panel size is applied after creation using `group.api.setSize()`

---

## [0.0.3] - 2025-01-04

### Added

#### Panel Positioning System
- **`position` property** - Specify panel location: `'left'`, `'right'`, `'top'`, `'bottom'`, `'center'`
- **`size` property** - Set initial size in pixels for positioned panels
- **`visible` property** - Control initial visibility (default: `True`)
- **`active` property** - Set which panel is active/focused on load
- **Automatic tabbing** - Panels with the same position become tabs in the same group

#### Initial Layout Support
- **`initialLayout` prop** - Load complex Dockview JSON layouts directly
- Layout JSON structure documented with examples
- Use `layout` output prop to capture layouts for reuse

#### Demo Application
- **Panel Positioning** - New demo page showing IDE-style layout with left sidebar, center content, and bottom console

### Fixed
- `activatePanelTrigger` now correctly finds and activates panels

### Technical Details
- Panels are created in position priority order: left → top → center → bottom → right
- Panels in the same position group use `direction: 'within'` for tabbing
- Initial active panel is set after all panels are created with a small delay for stability

---

## [0.0.2] - 2025-01-04

### Added

#### Programmatic Tab Switching
- **`activatePanelTrigger`** - New trigger prop to programmatically switch to/activate a specific panel tab via callback
- Supports both string and object forms:
  - String: `"panel-id"`
  - Object: `{"panelId": "panel-id", "timestamp": time.time()}`
- Timestamp ensures repeated activations of the same panel work correctly
- Demo page: `/tab-switching` showcasing button-triggered tab switching

#### Demo Application
- **Tab Switching** - New demo page demonstrating programmatic panel activation

### Technical Details
- Panel activation uses `panel.api.setActive()` method from dockview-core
- Falls back to `panels.find()` for reliable panel lookup
- Manually updates `activePanel` prop after activation

---

## [0.0.1] - 2025-01-04

### Added

#### Core Components
- **DashDockLayout** - Full-featured docking system with tabs, floating panels, and drag-and-drop
- **DashGridLayout** - Grid-based resizable panel layout with proportional sizing
- **DashSplitLayout** - Simple horizontal/vertical split panel system
- **DashPaneLayout** - Accordion-style collapsible panes

#### DashDockLayout Features
- Tab-based multi-panel interface
- Drag tabs between groups to reorganize
- Drag to edges to create split layouts (left, right, top, bottom)
- Floating groups (popout windows)
- Dynamic panel addition/removal via triggers
- Layout serialization and persistence (`layout`, `savedLayout`, `loadLayoutTrigger`)
- Panel event tracking (`activePanel`, `panelAdded`, `panelRemoved`, `panelCount`)
- Lock mode to prevent modifications
- Configurable gap between panel groups

#### Props System
- **Dynamic props** (update without recreation): `locked`, `gap`, `showAddButton`, `height`, `theme`
- **Construction-time props** (require recreation): `disableDnd`, `disableFloatingGroups`, `hideBorders`, `singleTabMode`
- **Trigger props**: `loadLayoutTrigger`, `addPanelTrigger`, `removePanelTrigger`, `clearTrigger`

#### Theming
- `dockview-theme-light` - Classic light theme
- `dockview-theme-dark` - Classic dark theme
- `dockview-theme-liquid-glass-light` - Apple WWDC 2025 Liquid Glass (light)
- `dockview-theme-liquid-glass-dark` - Apple WWDC 2025 Liquid Glass (dark)

#### Liquid Glass Theme Features
- Glassmorphism design with `backdrop-filter: blur()` effects
- Semi-transparent backgrounds with `rgba()` colors
- Frosted glass appearance with `saturate()` enhancement
- Rounded corners (12px containers, 16px floating panels)
- Subtle inner shadows for depth perception
- Safari support with `-webkit-backdrop-filter`

#### Enhanced Sash (Resize Divider) Styling
- Visual 3-dot handle indicator using CSS `::after` pseudo-element
- Smooth hover and active state transitions
- Theme-aware colors (light/dark adaptive)
- Backdrop blur on sashes for Liquid Glass themes
- Customizable via CSS variables

#### Scrollbar Styling
- Apple-style glass scrollbars
- Webkit scrollbar customization
- Mantine ScrollArea integration
- Theme-aware colors

#### Accessibility
- High contrast mode support (`prefers-contrast: high`)
- Reduced motion support (`prefers-reduced-motion: reduce`)
- Focus states for keyboard navigation
- WCAG-compliant text contrast in all themes

#### Demo Application
- **Home** - Feature overview with navigation cards
- **Dockview** - Interactive props control panel with live updates
- **GridView** - Orientation toggle and proportional layout demo
- **PaneView** - Collapsible accordion with layout JSON display
- **Themes** - Theme selector with sash customization controls
- **Persistence** - Save/load/reset layout demonstration

#### CSS Variables
- 30+ customizable CSS variables for theming
- Background, foreground, border colors
- Tab states (active/inactive, visible/hidden)
- Drag-and-drop highlight colors
- Pane and grid background colors

#### Build System
- React component bundling with Webpack
- Python wrapper auto-generation
- Source distribution (`.tar.gz`) support
- Development server with hot reload

### Technical Details

#### Dependencies
- `dockview-core@^3.1.1` - Core layout engine
- `dash>=3.0.0` - Dash framework requirement
- `react@18.2.0` - React framework
- `ramda@^0.26.1` - Functional programming utilities

#### Browser Support
- Chrome (latest)
- Firefox (latest)
- Safari (latest, with `-webkit-` prefixes)
- Edge (latest)

---

## [Unreleased]

### Planned
- TypeScript type definitions
- Additional layout presets
- Panel maximize/minimize animations
- Keyboard shortcuts for panel navigation
- RTL (right-to-left) language support

---

## Version History

| Version | Date | Description |
|---------|------|-------------|
| 1.0.0 | 2025-01-04 | Package renamed to dash-dock-view, first stable release |
| 0.0.7 | 2025-01-04 | Removed vertical tabs CSS hack, fixed drag-drop for all positions |
| 0.0.6 | 2025-01-04 | Toggle collapse behavior, enhanced drop zone indicators |
| 0.0.5 | 2025-01-04 | Vertical tabs, collapsed panels |
| 0.0.4 | 2025-01-04 | Hide close buttons, enhanced addPanelTrigger with positioning |
| 0.0.3 | 2025-01-04 | Panel positioning, initial visibility, active panel support |
| 0.0.2 | 2025-01-04 | Added programmatic tab switching with `activatePanelTrigger` prop |
| 0.0.1 | 2025-01-04 | Initial release with 4 layout components and Liquid Glass themes |
