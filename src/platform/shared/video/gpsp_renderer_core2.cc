// The renderer again, with its own state, for the Vita's CPU core 2 (see gpsp_renderer.cc)
#ifdef __VITA__
#define GPSP_WORKER 2
#include "gpsp_renderer.cc"
#endif
