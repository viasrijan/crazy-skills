---
name: ui-craft
description: "Use when building or refining any UI — components, pages, or design systems. Unified framework merging Vercel/Anthropics system design (tokens, anti-slop, WCAG) with Emil Kowalski motion polish (animation decision, easing, micro-interactions). Best of both for production-grade UI."
---

# UI Craft — Unified Framework (Base + Emil)

Composite of `frontend-design` (anthropics 818k + vercel-labs) + `emil-design-eng` (emilkowalski/skills 34.2k stars, 13M Sonner downloads) + `frontend-ui-engineering` + 11 Emil micro-skills.

Use this ONE skill instead of picking between Base and Emil. It orchestrates both in the optimal order.

## When to use

- Building any user-facing UI (React, Next.js, Vue) where it must look distinctive AND feel polished
- Auditing existing UI for both "AI slop" and motion taste issues
- You want the full pipeline: structure -> tokens -> motion -> polish -> verify
- Trigger keywords: `ui`, `frontend`, `component`, `design system`, `animation`, `motion`, `polish`, `landing`, `dashboard`, `modal`, `drawer`, `toast`

## Unified 5-Phase Workflow

Execute in order. Do not skip phases. Each phase gates the next.

### Phase 1 — Intent & Anti-Slop (Base: frontend-design)

**From Base:**
- Ask one question at a time if underspecified: what is UI for? who is user? success criterion? ("feels premium not template" vs "ship fast")
- Pick distinctive visual direction - do NOT default to centered card + purple gradient + blob illustration (the 3 AI slop patterns).
- Structure semantically: header, hero, feature grid, proof, CTA. Use shadcn/ui + Tailwind + React as default stack.

**Gate:** Visual direction chosen and documented before code.

### Phase 2 — Tokens & System (Base: frontend-design + frontend-ui-engineering)

**From Base:**
- Spacing: 4/8 scale only. Type: capped scale (no arbitrary sizes). Color: semantic tokens, no hex litter.
- Components small/focused. Check project `brand-guidelines` if present.
- WCAG 2.1 AA: contrast ≥4.5:1, keyboard operable, alt text.

**Gate:** Tokens defined, no hardcoded `16px`/`#aabbcc` without token.

### Phase 3 — Motion Decision (Emil: emil-design-eng Animation Decision Framework)

**From Emil - Answer in order before writing ANY animation:**

1. **Should this animate at all?**
   | Frequency | Decision |
   |---|---|
   | 100+/day (shortcuts, palette toggle) | **No animation ever** |
   | Tens/day (hover, list nav) | Remove or drastically reduce |
   | Occasional (modal, drawer, toast) | Standard 150-300ms |
   | Rare (onboarding, celebration) | Can add delight |

   Never animate keyboard-initiated actions. Raycast has no open/close animation for a reason.

2. **What is purpose?** Must be one: spatial consistency, state indication, explanation, feedback, preventing jarring change. If "looks cool" on frequent element -> delete.

3. **What easing?**
   - Entering/exiting -> `ease-out` or custom `--ease-out: cubic-bezier(0.23,1,0.32,1)`
   - Moving/morphing -> `ease-in-out` `cubic-bezier(0.77,0,0.175,1)`
   - Hover/color -> `ease`, constant -> `linear`
   - **Never `ease-in` on UI** (feels sluggish). Built-ins too weak - use easing.dev/easings.co.
   - Drawer: `--ease-drawer: cubic-bezier(0.32,0.72,0,1)`

4. **How fast?**
   | Element | Duration |
   |---|---|
   | Button press | 100-160ms |
   | Tooltip/popover | 125-200ms |
   | Dropdown/select | 150-250ms |
   | Modal/drawer | 200-500ms |
   | >300ms on UI | Block without justification |

   Perceived perf: 180ms feels faster than 400ms same load time.

**Gate:** Each animated element has documented why/easing/duration or explicit "no animation".

### Phase 4 — Implementation (Merged: Base tokens + Emil component principles)

**Apply both rule sets simultaneously:**

**Base implementation:**
- Build with React + Tailwind + shadcn. Keep components focused.

**Emil micro-rules (apply to every component):**
- Buttons: `transform: scale(0.97)` on `:active` with `transition: transform 160ms ease-out` (0.95-0.98 range)
- Never `scale(0)` -> `scale(0.95)` + `opacity: 0` (nothing appears from nothing)
- Popovers/dropdowns: `transform-origin: var(--transform-origin)` from trigger (modals keep `center`)
- Tooltips: skip delay/instant on subsequent hovers, 30-80ms stagger between items
- Use `transform` + `opacity` only (GPU). Never `width`/`height`/`margin`/`top`. Framer Motion: use `transform: "translateX()"` not `x:` prop.
- Entry: prefer `@starting-style` or `data-mounted`, not JS state flip
- Transitions > keyframes for interruptible UI (toasts). Springs `useSpring` for drag/gestures with `stiffness:100 damping:10` or `{duration:0.5 bounce:0.2}`
- Clip-path tricks: `inset(0 100% 0 0)` for reveals, tabs, hold-to-delete (2s linear on press, 200ms ease-out on release)
- Hover gated: `@media (hover: hover) and (pointer: fine)`
- CSS var on parent to drive child transform = recalc storm -> update `transform` directly

**Library picks (Emil: pick-ui-library):**
- Toast -> Sonner (`<Toaster />` + `toast()`), Drawer -> Vaul, not hand-rolled

**Gate:** Code follows Before/After table format ready for Phase 5.

### Phase 5 — Audit & Verify (Merged Vercel + Emil)

Run BOTH audits:

**A. Vercel audit (Base):**
- Fetch `https://raw.githubusercontent.com/vercel-labs/agent-skills/main/skills/web-design-guidelines/SKILL.md` if needed
- Output: `| Guideline | Severity | Location | Fix |`
- Check: no slop patterns, tokens used, semantic structure

**B. Emil review (review-animations):**
- 10 Non-Negotiables: justified motion, frequency-appropriate, responsive easing, sub-300ms, origin correctness, interruptibility, GPU-only, a11y, asymmetric timing, cohesion
- Flag hard: `transition: all`, `scale(0)`, `ease-in` on UI, animation on keyboard, >300ms, `transform-origin:center` on popover, keyframes on toasts, layout props, missing `prefers-reduced-motion`, ungated hover, symmetric press/release
- Output REQUIRED: `| Before | After | Why |` one row per issue, then Verdict tiers (Feel-breaking > Missed simplifications > Performance > Interruptibility > Origin > A11y) with **Block** / **Approve**

**C. Performance & A11y (both):**
- CSS animations off main thread (WAAPI) beat JS under load
- `prefers-reduced-motion: reduce` -> keep opacity/color, drop movement
- Axe/keyboard tab + contrast check

**Verification checklist (merged):**
- [ ] Distinctive direction chosen, no 3 slop patterns
- [ ] Spacing 4/8, type scale, semantic colors, WCAG AA
- [ ] Every animation has why/easing/duration or is deleted
- [ ] No `transition: all`, no `scale(0)`, no `ease-in` on UI, no duration >300ms without justification
- [ ] Buttons have `scale(0.97)` active, popovers origin-aware, `transform`/`opacity` only
- [ ] `@starting-style` or proper entry, stagger 30-80ms, hover gated
- [ ] Reduced-motion honored, Vercel + Emil tables produced, no Block verdicts

## References & Attribution

- **Base:** `anthropics/skills` frontend-design (Apache-2.0) + `vercel-labs/agent-skills` web-design-guidelines (MIT) — via `~/.config/opencode/skills/design/frontend-design/SKILL.md`
- **Emil:** `emilkowalski/skills` (MIT, 34.2k stars) — `emil-design-eng`, `animate`, `review-animations/STANDARDS.md`, `animation-vocabulary`, `apple-design`, `pick-ui-library`, `prototype`, `improve-animations`, `find-animation-opportunities` — via `~/.config/opencode/skills/extended/emil-design-eng/SKILL.md`
- **Extended Base:** `frontend-ui-engineering`, `canvas-design`, `performance-optimization`, `core-web-vitals`, `accessibility`, `best-practices`
- **When to delegate:** For deep animation builds use `animate` skill, for RN use `animate-expo`, for strict review use `review-animations`, for library choice use `pick-ui-library`, for prototyping variants use `prototype`

## Decision: When to use which layer

| Task | Primary | Secondary |
|---|---|---|
| New page/landing from scratch | ui-craft Phases 1-2 (Base) | Then 3-4 (Emil) |
| Fix janky motion only | ui-craft Phase 3-5 (Emil) | Skim Phase 1-2 |
| Component library / shadcn work | Phase 2 + 4 merged | - |
| Audit existing codebase | Phase 5 both tables | Follow remedial hierarchy: 1.Delete 2.Reduce 3.Easing 4.Origin 5.Interruptible 6.GPU 7.Asymmetric 8.Polish 9.A11y |
