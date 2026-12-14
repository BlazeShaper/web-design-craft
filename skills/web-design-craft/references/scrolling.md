# Scroll and spatial grids

Prefer native document scrolling. When a spatial gallery is explicitly wanted, confine the effect to that gallery and preserve an accessible reading order.

For a globe-like grid, rotate around a horizontal axis. The middle row comes forward while upper and lower rows recede. Let outer corners follow a broad, continuous arc. Keep text legible. An example gallery uses four columns above 1140 px, three from 761 to 1140 px, and two below. Choose actual breakpoints by measuring content.

Accumulate wheel input into one target. A critically damped spring can approach that target continuously. Preserve velocity when input changes direction. Do not restart an easing animation on every wheel event. Stop drawing at rest.

Test slow trackpad input, rapid reversal, page boundaries, keyboard access, touch, zoom, and reduced motion. Keep an ordinary grid or list available. Verify a resting pointer cannot trigger a card after a scroll.
