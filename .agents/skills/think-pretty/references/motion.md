# Motion by interaction

Name the trigger, what the user should follow and the final state. Start with CSS for simple feedback. Keep the outcome clear with motion disabled.

## Following a state change

| User need | What to reuse | What the product controls |
| --- | --- | --- |
| Track a row after insertion or removal | [AutoAnimate](https://auto-animate.formkit.com/#example-list) on the parent animates its direct children. | Give rows stable keys. Keep focus on a useful neighbor after deletion. |
| Recognize the same item in a new layout | Motion [React](https://motion.dev/docs/react-layout-animations) or [Vue](https://motion.dev/docs/vue-layout-animations) offers `layout` for reflow and `layoutId` for shared elements. | Pair matching items and preserve the return position. |
| Follow a panel as it closes | Motion [React](https://motion.dev/docs/react-animate-presence) or [Vue](https://motion.dev/docs/vue-animate-presence) supports keyed children with `AnimatePresence` and `exit`. | Restore focus and handle rapid reopen. Keep data changes independent of animation completion. |
| Notice a metric change | [Magic UI Number Ticker](https://magicui.design/docs/components/number-ticker) for React. | Use the exact final value immediately when readers need to compare numbers. |
| Drag an object within bounds | [Motion drag](https://motion.dev/docs/react-drag) for React handles movement and constraints. | Set the commit threshold, cancellation and button alternative. For reordering, see [sorting](components.md#sorting-and-moving-items). |

## Telling a story over time

- **Link a single demonstration to reading progress.** [Motion scroll](https://motion.dev/docs/scroll) maps a section's progress to animation. Keep native scrolling and define a readable start and end.
- **Coordinate several stages.** [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) can scrub a timeline and pin a scene. Map each stage to a content change. Release pins on teardown and let visitors skip to the result. Check the [standard license](https://gsap.com/community/standard-license/) for visual animation builders.
- **Trace a diagram or follow a route.** Anime.js v4 can [draw an SVG stroke](https://animejs.com/documentation/svg/createdrawable/) or [move an object along a path](https://animejs.com/documentation/svg/createmotionpath). Supply the actual path and keep its meaning legible in a still frame.

Test reversal, interruption and reduced motion on the target device. Check that touch scrolling, keyboard focus and navigation still work.
