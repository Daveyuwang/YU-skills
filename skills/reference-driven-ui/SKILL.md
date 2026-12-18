---
name: reference-driven-ui
description: >-
  Find and apply design references, UX patterns, reusable components, motion,
  and visual assets when designing or rebuilding a website or web app. Use for
  interactive websites, landing pages, portfolios, dashboards, and product UI
  when the brief calls for a new visual direction or interaction pattern.
---

# Reference-Driven UI

Deliver the requested design or working interface for the user's main task.
Use the brief, supplied references, existing components, design tokens and
supported devices to decide what must stay consistent.

## Resolve open design questions

Look for shipped examples where the brief leaves a meaningful decision
open. Inspect the actual layout or interaction when available. For media,
check the intended crop and resolution. Adapt the relevant principles into
an original design. Offer options when requested and otherwise choose a
coherent direction. Verify dependencies, usage rights and attribution for
external code and assets. Link sources that informed the result.

## Check the result

For implementation, use the project's stack and provide a runnable preview.
Inspect the rendered interface at representative sizes, including the
narrowest supported width. Compare it with the brief and exercise the main
flow, error recovery and relevant keyboard, touch and reduced-motion states.
For swipe controls, test scrolling from the control. Fix and recheck defects.
Distinguish observed behavior from anything judged on screenshots alone.

## Where to look

| Decision | Starting points |
| --- | --- |
| Visual language and composition | [Awwwards](https://www.awwwards.com/), [Recent](https://recent.design/websites), [Landbook](https://land-book.com/) |
| Product layout and UX flows | [Mobbin](https://mobbin.com/), [Refero](https://refero.design/how-it-works), [SaaSFrame](https://www.saasframe.io/) |
| Component primitives and reusable blocks | [shadcn/ui](https://ui.shadcn.com/), [21st.dev](https://21st.dev/community/components) or a library for the project's stack |
| Motion and microinteractions | [Aceternity UI](https://ui.aceternity.com/), [Magic UI](https://magicui.design/), [React Bits](https://reactbits.dev/) |
| Icons, photography, illustrations, and animation assets | [Lucide](https://lucide.dev/), [Unsplash](https://unsplash.com/), [Storyset](https://storyset.com/), [LottieFiles](https://lottiefiles.com/) |

For example, a comparison feature might use [JuxtaposeJS](https://juxtapose.knightlab.com/)
to study drag behavior. Dashboard work may benefit more from seeing how
a comparable product handles filters and empty states.
