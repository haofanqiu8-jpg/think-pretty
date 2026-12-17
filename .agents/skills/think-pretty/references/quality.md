# Checking the experience

Test relevant paths against the intended experience. Keep design rationale out of the interface.

## Browsing and understanding

- Start at likely entry points. Can visitors identify the subject, find what matters and recall the main point? Check navigation, anchors, return paths and link destinations.
- Verify claims against evidence. Check media rights, alternative text, initial loading and narrow-screen crops. Play videos and check captions. Essential content should stay readable on slow connections, with motion disabled and when media fails.

## Deciding and acting

Keep the affected item, key conditions and risks visible near the action. Repeat details to reduce reliance on memory.

| Situation | What to check |
| --- | --- |
| Loading or refreshing | Show progress, keep layouts stable and distinguish current results from stale ones. |
| Empty or filtered results | Distinguish an empty collection from a search with no matches. Help users get started or adjust filters. |
| Restricted access or temporary outage | Offer a practical next step without revealing restricted information. |
| Submission and completion | Prevent duplicate writes. Verify the final state and read back saved data when persistence matters. |
| Failure, interruption or return | Show what went wrong and which changes took effect. Preserve recoverable input so users can resume safely. |

## Shared checks

- At target viewport sizes, check hierarchy, reading order, typeface, size, line height and spacing. Try unusually short and long content. Ensure contrast of at least 4.5:1 for regular text and 3:1 for large text. Give status cues beyond color.
- Test in the audience's locale, even when the conversation uses another language. Check glyphs, line breaks, room for longer translations and local date and number formats. Where relevant, verify right-to-left layouts and mixed-direction text.
- Test keyboard and touch input, reduced motion, scrolling and focus, including where focus returns when an overlay closes.
- For implementations, check asset loading and console errors. Run the project's existing checks. Distinguish tested behavior, demos and unverified items.
