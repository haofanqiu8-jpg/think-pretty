# Choosing components by user task

Match the behavior to the existing stack. Prefer a native control or a project wrapper when it fits. Check the installed version and a real call site before adding a dependency. Keep business rules and data in the app.

## Navigation and views

| User task | Options and constraints |
| --- | --- |
| Navigate site sections | Use links. For expandable groups in React, consider [Radix Navigation Menu](https://www.radix-ui.com/primitives/docs/components/navigation-menu). Check keyboard access and dismissal. |
| Switch workspaces frequently | Keep destinations visible with [shadcn Sidebar](https://ui.shadcn.com/blocks/sidebar) (React). For a temporary panel on narrow screens, consider [Bootstrap Offcanvas](https://getbootstrap.com/docs/5.3/components/offcanvas/). Check backdrop and scrolling behavior. |
| Switch content in one area | Use [shadcn Tabs](https://ui.shadcn.com/docs/components/radix/tabs) in React. Check arrow keys in right-to-left layouts. If stacking helps people track the active panel, study [Aceternity Animated Tabs](https://ui.aceternity.com/components/tabs). |

## Filtering and filling out forms

| User task | Options and constraints |
| --- | --- |
| Apply one of a few mutually exclusive filters | Use Segmented from [Ant Design](https://ant.design/components/segmented/) (React) or [Element Plus](https://element-plus.org/en-US/component/segmented.html) (Vue). |
| Submit one of a few visible choices | Use [shadcn Radio Group](https://ui.shadcn.com/docs/components/radix/radio-group) (React). Show any conditions that affect the decision beside each option. |
| Search for a person or item by typing | Consider [MUI Autocomplete](https://mui.com/material-ui/react-autocomplete/) (React), [Reka UI Combobox](https://reka-ui.com/docs/components/combobox) (Vue), or [Bits UI Combobox](https://bits-ui.com/docs/components/combobox) (Svelte). Separate the query from the selected ID. Test duplicate names, keyboard selection and unmatched input. |
| Type or pick a date range | Check that [React Aria DateRangePicker](https://react-aria.adobe.com/DateRangePicker) supports the project's date format and calendar. Apply the product's rules for valid ranges. |
| Complete a form in stages and review progress | [Mantine Stepper](https://mantine.dev/core/stepper/) (React) shows the steps. The app handles validation, rules for skipping steps, and drafts. |

## Working with lists, details, and bulk actions

| User task | Options and constraints |
| --- | --- |
| Keep rows selected across pages | Use `preserveSelectedRowKeys` in [Ant Design Table](https://ant.design/components/table/) or `row-key` and `reserve-selection` in [Element Plus Table](https://element-plus.org/en-US/component/table.html). Make clear whether “Select all” covers the current page or all matching rows. |
| See the total selected across pages in a custom table | In [TanStack Table v8](https://tanstack.com/table/v8/docs/guide/row-selection), use `getRowId` with stable record IDs. With server-side pagination, count IDs set to `true` in `rowSelection`. `getSelectedRowModel()` includes only selected rows on the loaded page. |
| Inspect a record while working with other rows | For short details, expand the row inline with [TanStack Expanding](https://tanstack.com/table/v8/docs/guide/expanding). For repeated comparisons, keep a detail pane open. Add [shadcn Resizable](https://ui.shadcn.com/docs/components/radix/resizable) (React) if users need to drag the divider. Track the open record separately from the bulk selection. |
| Focus on one record and return to the list | Open a side panel with [shadcn Sheet](https://ui.shadcn.com/docs/components/radix/sheet) (React). If the task requires blocking background interaction, consider [Radix Dialog](https://www.radix-ui.com/primitives/docs/components/dialog) in modal mode. On close, restore focus to the original row and restore the scroll position. |
| Edit a cell or row in place | Use [PrimeVue DataTable](https://primevue.dev/datatable/#edit) (Vue) edit events to handle saving, cancellation, and recovery after a failed save. |

## Sorting and moving items

- For sortable lists, use dnd kit's `useSortable` in [React](https://dndkit.com/react/hooks/use-sortable/) or [Vue](https://dndkit.com/vue/composables/use-sortable/). In projects using `@dnd-kit/core`, follow the [legacy sortable API](https://dndkit.com/legacy/presets/sortable/overview/) to avoid mixing generations.
- For a DOM list, [SortableJS](https://github.com/SortableJS/Sortable) supports handles and touch. Use `onEnd` to sync the model.

For either approach, save the new order by stable ID. Offer a non-drag alternative and announce the new position. On failure, keep the draft for retry. After a timeout, check the saved order before resubmitting.

## Mobile panels and contextual help

| User task | Options and constraints |
| --- | --- |
| Choose an action from a bottom sheet | With [Vant ActionSheet](https://vant-ui.github.io/vant/#/en-US/action-sheet) (Vue), let the outcome of the action determine when the sheet closes. |
| Pull up details and still pan the map underneath | In Vue, set snap heights with `anchors` in [Vant FloatingPanel](https://vant-ui.github.io/vant/#/en-US/floating-panel). In an Ionic project, use [Sheet Modal](https://ionicframework.com/docs/api/modal#sheet-modal) with `breakpoints` for snap points and `backdropBreakpoint` to control when the backdrop becomes active. |
| Get a short hint on hover or focus | See Tooltip in [Radix](https://www.radix-ui.com/primitives/docs/components/tooltip), [shadcn](https://ui.shadcn.com/docs/components/radix/tooltip), [Ant Design](https://ant.design/components/tooltip/), or [Element Plus](https://element-plus.org/en-US/component/tooltip.html). For a custom trigger, see [Floating UI](https://floating-ui.com/docs/tooltip). Keep essential information visible on touchscreens. |
| Open nearby help or actions | Consider Popover from [Radix](https://www.radix-ui.com/primitives/docs/components/popover), [shadcn](https://ui.shadcn.com/docs/components/radix/popover), or [Ant Design](https://ant.design/components/popover/) for React, or [Element Plus](https://element-plus.org/en-US/component/popover.html), [Reka UI](https://reka-ui.com/docs/components/popover), or [Vant](https://vant-ui.github.io/vant/#/en-US/popover) for Vue. The [native Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API) works across frameworks. For custom positioning, see [Floating UI](https://floating-ui.com/docs/popover). |

## Loading and feedback

| User task | Options and constraints |
| --- | --- |
| Wait for content with a known layout | Show [shadcn Skeleton](https://ui.shadcn.com/docs/components/radix/skeleton) (React) only while data is loading. |
| Confirm an outcome or recover from an error | Use [Sonner](https://ui.shadcn.com/docs/components/radix/sonner) (React) for brief confirmations. Keep errors that require action near the affected controls with [Ant Design Alert](https://ant.design/components/alert/) or [Element Plus Alert](https://element-plus.org/en-US/component/alert.html). Preserve input and offer a retry. |

## Galleries, charts and canvases

- For swiping through a collection, [Embla Carousel](https://www.embla-carousel.com/docs/examples/predefined) supports gestures and thumbnails. Keep next and previous controls. For zooming into details, [PhotoSwipe v5](https://photoswipe.com/getting-started/) needs the full image dimensions and a working image link. For direct comparison, keep both items visible.
- Compare trends over time with [Apache ECharts line charts](https://echarts.apache.org/handbook/en/how-to/chart-types/line/basic-line/). Keep units and metric definitions consistent.
- For building workflows by dragging nodes onto a canvas, see [React Flow](https://reactflow.dev/examples/interaction/drag-and-drop). Use Pointer Events for touch support. The app handles persistence.
