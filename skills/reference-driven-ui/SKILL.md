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
2. **Find and inspect examples.** Search by page type plus the style, task, or
   interaction you need. View screenshots for layout and live demos or
   recordings for behavior. Note one concrete decision each example informs.
   Prefer shipped flows for UX. Try another source if you cannot inspect an
   example, and label any findings based only on text descriptions.
3. **Set the direction.** Pick an anchor reference and specify the layout,
   hierarchy, type, color, spacing, and interaction behavior that matter to the
   brief. Adapt the principles into an original design. If the user wants to
   choose, show distinct directions with references and tradeoffs, then use
   their selection.
4. **Build in the project's stack.** Reuse local components and assets first.
   Before adopting external code or media, check the exact source, stack fit,
   dependencies, license, and attribution terms. Adapt them to the project's
   tokens. Keep existing defaults and flows unless the brief changes them.
5. **Verify the result.** For implementation, render the UI at relevant wide
   and narrow widths and compare it with the chosen direction. Exercise the
   primary flow and its key states with the relevant inputs, including keyboard
   and touch. If the design uses motion, check reduced-motion behavior and
   mobile scrolling. Fix issues and recheck. Report the chosen direction, link
   to the references and external resources used, and summarize browser checks.
   For design-only work, deliver the direction and references.

## Where to look

| Decision | Starting points |
| --- | --- |
| Visual language and composition | [Awwwards](https://www.awwwards.com/), [Recent](https://recent.design/websites), [Landbook](https://land-book.com/) |
| Product layout and UX flows | [Mobbin](https://mobbin.com/), [Refero](https://refero.design/how-it-works), [SaaSFrame](https://www.saasframe.io/) |
| Component primitives and reusable blocks | [shadcn/ui](https://ui.shadcn.com/), [21st.dev](https://21st.dev/community/components) or a library for the project's stack |
| Motion and microinteractions | [Aceternity UI](https://ui.aceternity.com/), [Magic UI](https://magicui.design/), [React Bits](https://reactbits.dev/) |
| Icons, photography, illustrations, and animation assets | [Lucide](https://lucide.dev/), [Unsplash](https://unsplash.com/), [Storyset](https://storyset.com/), [LottieFiles](https://lottiefiles.com/) |

For an **interactive editorial site**, find a live showcase via Awwwards'
Interaction Design or Scrolling tags, or search Recent by site type. Inspect how
the site reveals content and prototype the chosen behavior with the project's
motion tools or a compatible component.
For a **minimal dashboard**, start with comparable filters, tables, and empty
states in SaaSFrame or Mobbin and build on the project's UI primitives.

## Optional delegation

If delegation is available and permitted, have subagents independently source
visual references, UX patterns and components, or media assets. Give them the
same brief and ask for direct links, what to use, and any license or stack
constraints. The lead agent selects the direction, assigns separate files if
delegating implementation, and verifies the integrated UI.
