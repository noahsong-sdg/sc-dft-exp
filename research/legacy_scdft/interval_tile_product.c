/* Outward binary64 interval matrix product for bounded saved-data tiles.
 * No material loader, kernel approximation, BLAS, inverse or norm adoption.
 * Protocol: native int32 m,k,n; A lower/upper then B lower/upper (row major).
 * Output: C lower then upper, row major. Standalone process owns FP mode.
 */
#pragma STDC FENV_ACCESS ON
#include <fenv.h>
#include <float.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void fail(const char *message) {
    fprintf(stderr, "%s\n", message);
    exit(1);
}

static double step(double value, double direction) {
    if (!isfinite(value)) fail("Nonfinite interval intermediate");
    double result = nextafter(value, direction);
    if (!isfinite(result)) fail("Enclosure exceeds finite binary64 range");
    return result;
}

static double *read_interval(size_t count) {
    double *values = malloc(2 * count * sizeof(double));
    if (!values) fail("Allocation failed");
    if (fread(values, sizeof(double), 2 * count, stdin) != 2 * count)
        fail("Truncated interval input");
    for (size_t i = 0; i < count; ++i)
        if (!isfinite(values[i]) || !isfinite(values[count+i]) || values[i] > values[count+i])
            fail("Ordered finite interval endpoints required");
    return values;
}

int main(void) {
    if (sizeof(double) != 8 || FLT_RADIX != 2 || DBL_MANT_DIG != 53 || DBL_MAX_EXP != 1024 || FLT_EVAL_METHOD != 0)
        fail("Binary64 required");
    if (fesetround(FE_TONEAREST) || fegetround() != FE_TONEAREST)
        fail("Nearest rounding unavailable");
    volatile double tiny = DBL_MIN, half = 0.5, sub = 0x0.0000000000001p-1022;
    volatile double gradual = tiny * half, twice = sub + sub;
    if (gradual != 0x0.8p-1022 || twice != 0x0.0000000000002p-1022
            || nextafter(0.0, INFINITY) != sub)
        fail("Gradual underflow required");
    int32_t shape[3];
    if (fread(shape, sizeof(int32_t), 3, stdin) != 3) fail("Missing tile shape");
    int m=shape[0], k=shape[1], n=shape[2];
    /* Existing compact rank <=64; at most256 input columns per proof tile. */
    if (m<1 || m>64 || k<1 || k>64 || n<1 || n>256) fail("Outside bounded tile domain");
    size_t ac=(size_t)m*k, bc=(size_t)k*n, cc=(size_t)m*n;
    double *a=read_interval(ac), *b=read_interval(bc);
    if (fgetc(stdin) != EOF) fail("Trailing interval input");
    double *c=malloc(2*cc*sizeof(double));
    if (!c) fail("Allocation failed");
    for (int i=0; i<m; ++i) for (int j=0; j<n; ++j) {
        double lo=0.0, hi=0.0;
        for (int r=0; r<k; ++r) {
            size_t ai=(size_t)i*k+r, bi=(size_t)r*n+j;
            double p[4]={a[ai]*b[bi], a[ai]*b[bc+bi], a[ac+ai]*b[bi], a[ac+ai]*b[bc+bi]};
            for (int t=0;t<4;++t) if (!isfinite(p[t])) fail("Nonfinite interval product");
            double low=fmin(fmin(p[0],p[1]),fmin(p[2],p[3]));
            double high=fmax(fmax(p[0],p[1]),fmax(p[2],p[3]));
            low=step(low,-INFINITY); high=step(high,INFINITY);
            lo=step(lo+low,-INFINITY); hi=step(hi+high,INFINITY);
        }
        c[(size_t)i*n+j]=lo; c[cc+(size_t)i*n+j]=hi;
    }
    if (fwrite(c,sizeof(double),2*cc,stdout)!=2*cc || fflush(stdout)) fail("Output write failed");
    free(a);free(b);free(c);
    return 0;
}
