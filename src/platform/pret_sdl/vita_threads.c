// PS Vita: draws the picture's lines on the three CPU cores a game can use.
#ifdef __VITA__
#include <stdint.h>
#include <stdbool.h>
#include <psp2/kernel/threadmgr.h>
#include <psp2/kernel/cpu.h>

#include <arm_neon.h>
#include "global.h"

#define CHUNK 8

uint16_t *gVitaTex; // locked texture memory, or NULL
int gVitaTexPitch;

// GBA colours (5-5-5) to the GPU's 5-6-5
void Vita_ConvertLines(const uint16_t *framebuf, int first, int last)
{
    const uint16_t *src = framebuf + first * DISPLAY_WIDTH;
    for (int y = first; y < last; y++) {
        uint16_t *dst = (uint16_t *)((uint8_t *)gVitaTex + y * gVitaTexPitch);
        int x = 0;
        for (; x + 8 <= DISPLAY_WIDTH; x += 8, src += 8, dst += 8) {
            uint16x8_t c = vld1q_u16(src);
            uint16x8_t o = vshlq_n_u16(vandq_u16(c, vdupq_n_u16(0x7FE0)), 1);
            o = vorrq_u16(o, vandq_u16(c, vdupq_n_u16(0x1F)));
            o = vorrq_u16(o, vandq_u16(vshrq_n_u16(c, 4), vdupq_n_u16(0x20)));
            vst1q_u16(dst, o);
        }
        for (; x < DISPLAY_WIDTH; x++, src++, dst++)
            *dst = (uint16_t)(((*src & 0x7FE0) << 1) | (*src & 0x1F) | ((*src >> 4) & 0x20));
    }
}

extern void gpsp_draw_lines0(uint16_t *framebuf, int first, int last);
extern void gpsp_draw_lines1(uint16_t *framebuf, int first, int last);
extern void gpsp_draw_lines2(uint16_t *framebuf, int first, int last);
typedef void (*DrawFn)(uint16_t *, int, int);
static const DrawFn sDraw[3] = { gpsp_draw_lines0, gpsp_draw_lines1, gpsp_draw_lines2 };

int gPortSkipDraw = 0;

static SceUID sStart[2], sDone;
static int sWorkers = -1; // -1: not started yet
static uint16_t *sFb;
static int sLines, sNext;

static void DrawChunks(DrawFn fn)
{
    int first;
    while ((first = __atomic_fetch_add(&sNext, CHUNK, __ATOMIC_RELAXED)) < sLines) {
        int last = first + CHUNK < sLines ? first + CHUNK : sLines;
        fn(sFb, first, last);
        if (gVitaTex != NULL)
            Vita_ConvertLines(sFb, first, last);
    }
}

static int Worker(SceSize args, void *argp)
{
    int n = *(int *)argp;
    (void)args;
    for (;;) {
        sceKernelWaitSema(sStart[n], 1, NULL);
        DrawChunks(sDraw[n + 1]);
        sceKernelSignalSema(sDone, 1);
    }
    return 0;
}

static void StartWorkers(void)
{
    static const int cpu[2] = { SCE_KERNEL_CPU_MASK_USER_1, SCE_KERNEL_CPU_MASK_USER_2 };
    sWorkers = 0;
    sceKernelChangeThreadCpuAffinityMask(sceKernelGetThreadId(), SCE_KERNEL_CPU_MASK_USER_0);
    sDone = sceKernelCreateSema("draw_done", 0, 0, 2, NULL);
    if (sDone < 0)
        return;
    for (int i = 0; i < 2; i++) {
        SceUID t;
        sStart[i] = sceKernelCreateSema("draw_start", 0, 0, 1, NULL);
        t = sceKernelCreateThread("draw_lines", Worker, 0x10000100, 0x10000, 0, cpu[i], NULL);
        if (sStart[i] < 0 || t < 0 || sceKernelStartThread(t, sizeof(i), &i) < 0)
            return; // the cores that did start, plus this one, do all the lines
        sWorkers++;
    }
}

void Vita_DrawLines(uint16_t *framebuf, int lines)
{
    if (sWorkers < 0)
        StartWorkers();
    sFb = framebuf;
    sLines = lines;
    __atomic_store_n(&sNext, 0, __ATOMIC_RELEASE);
    for (int i = 0; i < sWorkers; i++)
        sceKernelSignalSema(sStart[i], 1);
    DrawChunks(sDraw[0]);
    for (int i = 0; i < sWorkers; i++)
        sceKernelWaitSema(sDone, 1, NULL);
}
#endif
