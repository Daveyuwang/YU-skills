---
name: reference-driven-ui
description: >-
  Find and apply design references, UX patterns, reusable components, motion,
  and visual assets when designing or rebuilding a website or web app. Use for
  interactive websites, landing pages, portfolios, dashboards, and product UI
  when the brief calls for a new visual direction or interaction pattern.
---

# Reference-Driven UI

## Workflow

1. **Read the brief and the existing UI.** Identify the chosen style, primary
   user task, target devices, stack, and existing components. Use the user's
   references as the starting point. Research the design decisions still open.
2. **Find and inspect examples.** Search by page type and style for layout,
   and by the interaction's name for behavior. Inspect screenshots and try a
   working demo of the main interaction when available. Note one decision
   each example informs. Prefer shipped flows, switch sources when blocked,
   and label findings based only on text descriptions.
3. **Set the direction.** Pick an anchor reference and specify the layout,
   hierarchy, type, color, spacing, and interaction behavior that matter to the
   brief. For media-led designs, look to original publishers and check the
   actual files at their intended crops and sizes before locking the layout.
   Adapt the principles into an original design. If the user wants to choose,
   show distinct directions with references and tradeoffs, then use their choice.
4. **Build in the project's stack.** Prefer existing components, native
   controls, and local assets where they fit. Check the source, stack fit,
   dependencies, license, and attribution terms before adopting external code
   or media. Apply the project's tokens and preserve defaults and flows unless
   the brief changes them.
5. **Verify the result.** Render at representative sizes and the narrowest
   supported width. Compare with the chosen direction and check that controls
   fit their containers. Exercise the main flow and key states with relevant
   inputs, including keyboard and touch. For drag or swipe controls, test page
   scrolling with a touch gesture starting on the control. Check reduced motion
   where relevant. Fix issues and recheck. Share the direction and direct source
   links, plus a runnable preview and browser checks for implementation work.

## Where to look

| Decision | Starting points |
| --- | --- |
| Visual language and composition | [Awwwards](https://www.awwwards.com/), [Recent](https://recent.design/websites), [Landbook](https://land-book.com/) |
| Product layout and UX flows | [Mobbin](https://mobbin.com/), [Refero](https://refero.design/how-it-works), [SaaSFrame](https://www.saasframe.io/) |
| Component primitives and reusable blocks | [shadcn/ui](https://ui.shadcn.com/), [21st.dev](https://21st.dev/community/components) or a library for the project's stack |
| Motion and microinteractions | [Aceternity UI](https://ui.aceternity.com/), [Magic UI](https://magicui.design/), [React Bits](https://reactbits.dev/) |
| Icons, photography, illustrations, and animation assets | [Lucide](https://lucide.dev/), [Unsplash](https://unsplash.com/), [Storyset](https://storyset.com/), [LottieFiles](https://lottiefiles.com/) |

For an **interactive editorial site**, use Awwwards or Recent for layout. Find
a working example of the specific behavior, such as [JuxtaposeJS](https://juxtapose.knightlab.com/)
for image comparison, and try it before prototyping.
For a **minimal dashboard**, start with comparable filters, tables, and empty
states in SaaSFrame or Mobbin and build on the project's UI primitives.

## Optional delegation

If delegation is available and permitted, have subagents independently source
visual references, UX patterns and components, or media assets. Give them the
same brief and ask for direct links, what to use, and any license or stack
constraints. The lead agent selects the direction, assigns separate files if
delegating implementation, and verifies the integrated UI.
