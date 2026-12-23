# Accessible component acceptance checks

## UI-A · Confirmation dialog
Use an existing tested primitive when available. Give it a visible accessible title and appropriate initial focus, often the least destructive action for irreversible changes. Keep background interaction inert during modality. Verify forward and reverse Tab, Escape, explicit close and focus return. If the opener has been removed, return focus to the next logical item. Handle errors inside the dialog with the user's context intact. Test an expired permission during submission. Consult [W3C dialog guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) for interaction details.

## UI-B · Results table
Use table semantics for reading and comparing records. Adopt an interactive grid only when users need its cell navigation and editing model. Test sortable headers and exposed sort state, row-specific action names, long names, empty results, server pagination and bounded overflow. Specify whether bulk actions affect this page or all matching records. Reconfirm scope when filters change. Provide a useful text equivalent for chart-only conclusions.

## UI-C · Handoff check
For each consequential action record trigger, pending treatment, success feedback, failure message, recovery, keyboard route and narrow-screen behavior. Example: a rejected email field stays editable, receives a linked error in words, preserves other fields and can be corrected without a pointer. Check zoom, text expansion, contrast and reduced motion. Screenshots can establish clipping. Verify interaction and assistive semantics separately. Use the [WCAG 2.2 criteria](https://www.w3.org/TR/WCAG22/) for scoped conformance work.
