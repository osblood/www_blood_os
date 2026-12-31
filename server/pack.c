/* pack.bin: a2b90735e071ffc4fe24ec5e3f77c0b232923ecaea4d9c54bf74b9fa374a79b4 */
#include <stdint.h>

#ifdef __APPLE__
#define NAME "_www_pack"
#define END_LABEL "Lwww_pack_end"
#define BEGIN ".section __TEXT,__const\n"
#define END "\n.text\n"
#else
#define NAME "www_pack"
#define END_LABEL ".Lwww_pack_end"
#define BEGIN ".pushsection .rodata\n"
#define END "\n.popsection\n"
#endif
/* The size is worked out here, not from two addresses: the linker of a Mac may move what has a name. */
__asm__(BEGIN ".balign 16\n" NAME ":\n.incbin \"pack.bin\"\n" END_LABEL ":\n"
        ".balign 8\n" NAME "_len:\n.quad " END_LABEL " - " NAME "\n" END);
extern const uint8_t www_pack[] __attribute__((visibility("hidden")));
extern const uint64_t www_pack_len __attribute__((visibility("hidden")));

/* Copies `len` bytes from `at` of the pack, and says how many that were. */
uint64_t www_pack_copy(uint8_t *out, uint64_t len, uint64_t at) {
    if (at > www_pack_len) return 0;
    if (len > www_pack_len - at) len = www_pack_len - at;
    __builtin_memcpy(out, www_pack + at, len);
    return len;
}
