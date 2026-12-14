# Intentional previews

Use a preview when it helps people compare items without leaving the page. Keep direct activation immediate.

- Start with 120 ms of stillness, then a 480 ms progress ring near the pointer. Tolerate about 8 px of jitter. Tune with actual trackpad and mouse input. Make the ring ignore pointer events.
- Track one pending card and one preview. Cancel on scrolling, exit, another target, Escape, blur, or a layout change. A card scrolling under a stationary pointer must stay closed. Exclude embedded actions such as favorites.
- Open only after the ring completes. Grow from the source card and clamp to the viewport. A two-by-two footprint can work in a spacious grid. Keep neighbors fixed. Keep the enlarged region interactive, then make the closing overlay inert and return it to the original position.
- Provide immediate keyboard and touch access. Use a visible information control on touch screens. With reduced motion, keep the indicator static and suppress expansion movement.
- Test rapid crossings, reversed scroll, edge cards, actual image height, and closing with Escape. Check that pressing a direct action during the delay still works.
