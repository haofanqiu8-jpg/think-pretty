# 按界面任务选组件

先看项目组件、调用处和依赖。只查相关区域，动效按变化找。按行为和技术栈筛选，目录外也可检索。候选不能完整表达交互时，可只借用底层能力，自行设计呈现方式。

原生元素和项目样式足够时直接沿用。选用外部组件前核实 API、版本、主题与许可，尤其留意 PrimeVue 和 Aceternity UI。说明复用范围和缺口，区分实际接入和仅供借鉴。

## 站点导航与内容浏览

- 站内跳转先用语义化导航和链接，多组栏目展开可查 [Radix Navigation Menu](https://www.radix-ui.com/primitives/docs/components/navigation-menu)（React）。
- 横竖屏需要不同构图时用 [picture](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture) 切换裁切版本。组图浏览见下文的 Embla。
- 需要随阅读进度演示变化时可用 [Motion scroll](https://motion.dev/docs/scroll)。保留原生滚动，减少动态效果时仍能直接阅读。

## 导航与视图切换

| 需求 | 候选与适用条件 |
| --- | --- |
| 高频切换工作区 | 常驻入口用 [shadcn Sidebar](https://ui.shadcn.com/blocks/sidebar)（React）。窄屏临时展开可用 [Bootstrap Offcanvas](https://getbootstrap.com/docs/5.3/components/offcanvas/)，核对遮罩与滚动。 |
| 同一区域切换内容 | [shadcn Tabs](https://ui.shadcn.com/docs/components/radix/tabs) 关联标签与面板。需要体现卡片前后关系可参考 [Aceternity Animated Tabs](https://ui.aceternity.com/components/tabs)（React）。 |

## 筛选栏与表单

| 需求 | 候选与适用条件 |
| --- | --- |
| 切换列表筛选条件 | 少量互斥选项用 Segmented，查 [Ant Design](https://ant.design/components/segmented/)（React）或 [Element Plus](https://element-plus.org/en-US/component/segmented.html)（Vue）。 |
| 从少数可见选项中提交一个值 | [shadcn Radio Group](https://ui.shadcn.com/docs/components/radix/radio-group)（React），选项旁保留影响决定的条件。 |
| 输入关键词找人或对象 | [MUI Autocomplete](https://mui.com/material-ui/react-autocomplete/)（React）、[Reka UI Combobox](https://reka-ui.com/docs/components/combobox)（Vue）、[Bits UI Combobox](https://bits-ui.com/docs/components/combobox)（Svelte）。区分输入词和已选 ID，确认是否允许自由输入。 |
| 键入或点选起止日期 | [React Aria DateRangePicker](https://react-aria.adobe.com/DateRangePicker)，业务限定可选范围。 |
| 分步填写并回看进度 | [Mantine Stepper](https://mantine.dev/core/stepper/)（React）呈现步骤。校验、跳步条件和草稿由应用管理。 |

## 列表、详情与批量操作

| 需求 | 候选与适用条件 |
| --- | --- |
| 跨页保留勾选 | [Ant Table](https://ant.design/components/table/) 用 `preserveSelectedRowKeys`，[Element Plus Table](https://element-plus.org/en-US/component/table.html) 用 `row-key` 和 `reserve-selection`。明确全选范围是本页还是全部匹配项。 |
| 自有表格统计跨页选中数 | [TanStack Table v8](https://tanstack.com/table/v8/docs/guide/row-selection) 用 `getRowId` 绑定业务 ID。服务端分页按 `rowSelection` 中选中的 ID 计总数，`getSelectedRowModel()` 只含本页数据。 |
| 看一条明细，仍能操作其他行 | 短内容查 [TanStack Expanding](https://tanstack.com/table/v8/docs/guide/expanding) 行内展开。连续比对用常驻分栏，需要拖动调宽再用 [shadcn Resizable](https://ui.shadcn.com/docs/components/radix/resizable)（React）。当前查看项与批量勾选分开维护。 |
| 暂时专注一条记录，办完回原处 | [shadcn Sheet](https://ui.shadcn.com/docs/components/radix/sheet)（React）侧边展开。需要阻断背景操作时可用 [Radix Dialog](https://www.radix-ui.com/primitives/docs/components/dialog)。关闭后恢复原行焦点和滚动位置。 |
| 在表内改单元格或整行 | [PrimeVue DataTable](https://primevue.dev/datatable/#edit)（Vue）提供编辑事件，接入保存、取消和失败恢复。 |

## 移动端与局部提示

| 需求 | 候选与适用条件 |
| --- | --- |
| 从底部挑一个动作 | [Vant ActionSheet](https://vant-ui.github.io/vant/#/en-US/action-sheet)（Vue），按动作结果决定关闭时机。 |
| 上拉看详情，仍能拖动底图 | Vue 用 [Vant FloatingPanel](https://vant-ui.github.io/vant/#/en-US/floating-panel) 的 `anchors` 设多档高度。已有 Ionic 时用 [Sheet Modal](https://ionicframework.com/docs/api/modal#sheet-modal) 的 `breakpoints` 设停靠点，`backdropBreakpoint` 控制何时遮挡背景。 |
| 悬停或聚焦时补充短提示 | Tooltip 可查 [Radix](https://www.radix-ui.com/primitives/docs/components/tooltip)、[shadcn](https://ui.shadcn.com/docs/components/radix/tooltip)、[Ant](https://ant.design/components/tooltip/)、[Element Plus](https://element-plus.org/en-US/component/tooltip.html)。关键信息直接显示，触屏需可达。 |
| 点开局部说明或操作 | Popover 可查 React 的 [Radix](https://www.radix-ui.com/primitives/docs/components/popover)、[shadcn](https://ui.shadcn.com/docs/components/radix/popover)、[Ant](https://ant.design/components/popover/)，Vue 的 [Element Plus](https://element-plus.org/en-US/component/popover.html)、[Reka UI](https://reka-ui.com/docs/components/popover)、[Vant](https://vant-ui.github.io/vant/#/en-US/popover)，或[原生 HTML](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)。自定义定位查 [Floating UI](https://floating-ui.com/docs/tooltip)。 |

## 加载与操作反馈

| 需求 | 候选与适用条件 |
| --- | --- |
| 等待已知结构的数据 | [shadcn Skeleton](https://ui.shadcn.com/docs/components/radix/skeleton)（React）仅用于真实加载过程。 |
| 告知结果或引导恢复 | 短暂回执可用 [Sonner](https://ui.shadcn.com/docs/components/radix/sonner)（React）。需处理的错误留在相关区域，查 [Ant Alert](https://ant.design/components/alert/) 或 [Element Plus Alert](https://element-plus.org/en-US/component/alert.html)，保留输入和重试入口。 |

## 内容展示与画布

- 翻看图片或作品用 [Embla Carousel](https://www.embla-carousel.com/docs/examples/predefined) 的手势与缩略图。需要同时比较时优先并排。
- 比较时间趋势查 [Apache ECharts 折线图](https://echarts.apache.org/handbook/en/how-to/chart-types/line/basic-line/)，统一单位和数据口径。
- 拖入节点搭建流程查 [React Flow](https://reactflow.dev/examples/interaction/drag-and-drop)，触屏参考 Pointer Events，数据保存由项目处理。

## 动效按变化选择

| 用户需要跟踪什么 | 候选与适用条件 |
| --- | --- |
| 列表增删后的自动补位 | [FormKit AutoAnimate](https://auto-animate.formkit.com/#example-list) 绑定父容器，作用于直接子项。 |
| 同一对象换位置或跨视图延续 | Motion 的 `layout` 处理重排，`layoutId` 关联共享元素。查 [React](https://motion.dev/docs/react-layout-animations) 或 [Vue](https://motion.dev/docs/vue-layout-animations)。 |
| 元素移除前的退场 | Motion AnimatePresence 配合稳定的 `key` 和 `exit`，查 [React](https://motion.dev/docs/react-animate-presence) 或 [Vue](https://motion.dev/docs/vue-animate-presence)。数据生效和焦点去向由应用决定。 |
| 指标数值变化 | [Magic UI Number Ticker](https://magicui.design/docs/components/number-ticker)（React）适合突出变化。需快速核对时直接显示终值。 |
