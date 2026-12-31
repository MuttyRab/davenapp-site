# The way from the menorah to the gold words

One camera move, rendered whole: the table of the Chanukah picture goes on, and on it lies the siddur of the Kedusha scene. The phone is taken from its place and laid on the leather. The first picture is the last one of the film of the days, the last picture is the first one of the Kedusha film.

- `passage.py <desk|port> <samples> <scale %> <threads> <pictures> <of>`: the scene. `LOOK=1` one plain picture; `ROOM=1 LOOK=1` what lies above it, small, for tall screens; otherwise the layers of the standard in `../RENDERING.md`: base with a dark screen, the light the screen throws (three zones), its own strength at every pixel, U and V, depth, coverage; and beside it a json with the corners, the camera and the flames.
- `run.py <folder> [threads]`: all 49 of both forms, widest gaps first, only what is missing, with a manifest.
- `put.py <folder> <out>`: layers + the app's own pages → pictures. A new screen: change `PAGES`, run it again; nothing is rendered.
- `../tools/passage_roll.py`: adds them to the film of the days, whose own pictures stay byte for byte as they are.
