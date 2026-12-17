// The renderer again, with its own state, for the Vita's CPU core 1 (see gpsp_renderer.cc)
#ifdef __VITA__
#define GPSP_WORKER 1
#include "gpsp_renderer.cc"
#endif
