# UI library and component decisions

Do not install candidates without verifying installed framework compatibility, version support, license, accessibility, theming/SSR, bundle and actual need. Existing design system takes precedence; choose one styling approach and avoid overlapping UI kits.

| Need | Prefer | Alternative when warranted |
|---|---|---|
| Basic forms/buttons | Semantic HTML + project styles | Existing component primitives for visual consistency |
| General CSS | Native CSS, variables, CSS Modules or framework styles | Tailwind if existing/style workflow benefits; avoid mixing arbitrary CSS architectures |
| Styling variants | class map, CSS states, typed component variants | CVA or clsx/tailwind-merge when existing semantics/scale justify; not for a single class |
| Highly branded app | Tokens + native/headless primitives | shadcn/ui-style owned components or Radix/headless library where keyboard/ARIA complexity benefits |
| Enterprise component set | Existing UI library | Material UI, Ant Design, PrimeVue, Angular Material or ecosystem equivalent if its design/API fits; avoid full kit for a handful of controls |
| Accessible dialog/menu/select/combobox | Native controls or existing tested primitives | Headless UI/Radix/React Aria or framework equivalent when native insufficient; validate keyboard/focus |
| Icons | Existing icon set, appropriate accessible label for actions | Lucide or project chosen set; avoid duplicate packs and huge imports |
| Animation | CSS transitions, reduced-motion handling | Motion or existing library for complex orchestrated interactions; don't animate every element |
| Data table | Semantic table and bounded server pages | TanStack Table for custom headless logic; AG Grid or enterprise grid when complex grouping/pivot/edit requirements + license support justify; validate row identity and keyboard |
| Large list | Pagination or bounded results | TanStack Virtual/react-window/framework equivalent only when measured DOM scale warrants; test focus, scroll, sizing |
| Basic chart | Existing chart primitive or semantic table | Recharts, Chart.js, ECharts, D3 when complexity/custom visualization fits; provide units, accessibility and bounded data |
| Geospatial map | Existing supported map provider | Leaflet for typical simple maps, MapLibre GL for vector tiles/advanced styling, commercial providers if terms/costs and requirements justify; dispose layers/listeners |
| Rich text | Plain textarea if sufficient | TipTap/ProseMirror/Lexical or framework equivalent if editable structure/collaboration needed; sanitize render, validate persisted format |
| Drag/drop | Native reorder controls for accessible basic need | dnd-kit or existing equivalent for complex layouts; keyboard alternative, stable IDs, server consistency |
| Internationalization | Intl and framework locale routing | i18next/next-intl or existing tooling for production translation workflows; locale, plural, timezone and RTL tests |
| Images | Real appropriate user assets/authorized images, native responsive images | Framework image pipeline when hosting/runtime supports it; lazy below fold, size critical images appropriately |
| Component documentation | Existing examples/typed docs | Storybook for meaningful shared component library/isolated visual tests; not every tiny app |
| Responsive CSS | Grid, flex, intrinsic min/max, sensible breakpoints | Container queries when supported and components depend on available width |
| Typography and theme | Tokenized type scale, system/authorized fonts, CSS variables | Theme library only if needed by existing system; avoid inconsistent inline values |

## Component structure

Route owns navigation, loading and feature composition; feature owns domain UI and data/action coordination; shared primitive owns generic semantics and visuals. Use composition (slots/children) and narrowly typed props before inheritance, render-prop factories or repetitive adapters. Prefer an explicit conditional for meaningful alternate UI; use variant maps for predictable labels/styles and lookup tables for static differences. Preserve accessibility behavior and user feedback on every branch. No placeholder component tree just to pass a build. Use visually meaningful real assets and keep design distinct. Don't copy existing proprietary exact UI without permission.
