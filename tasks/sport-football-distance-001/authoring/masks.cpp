// Mask one trimmed stream of 1280x720, 8-bit planar YUV 4:2:0 frames.
// All coordinates are in the source image, with the origin at top left.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstring>

namespace {
constexpr int width = 1280, height = 720;
constexpr int frame_size = width * height * 3 / 2;
unsigned char frame[frame_size], grass[frame_size];

struct Box {
    int number, x, y, w, h;
};

// Frame numbers are absolute and zero-based. Even coordinates align chroma.
constexpr Box first[] = {
    {2205, 780, 282, 30, 70}, {2206, 770, 276, 36, 74},
    {2207, 762, 274, 42, 76}, {2208, 748, 266, 52, 80},
    {2209, 738, 262, 60, 82}, {2210, 730, 256, 64, 90},
    {2211, 718, 254, 68, 88}, {2212, 708, 252, 72, 88},
    {2213, 698, 254, 78, 88}, {2214, 692, 254, 78, 90},
    {2215, 686, 256, 80, 90}, {2216, 680, 258, 84, 92},
    {2217, 676, 264, 86, 92}, {2218, 674, 266, 88, 92},
    {2219, 674, 270, 88, 92}, {2220, 674, 272, 88, 94},
    {2221, 674, 274, 88, 94}, {2222, 678, 274, 86, 94},
    {2223, 686, 276, 84, 90}, {2224, 692, 274, 84, 88},
};
constexpr Box second[] = {
    {2720, 838, 298, 34, 72}, {2721, 826, 290, 38, 78},
    {2722, 814, 282, 48, 84}, {2723, 804, 280, 52, 84},
    {2724, 798, 278, 56, 86}, {2725, 788, 276, 64, 86},
    {2726, 784, 272, 68, 92}, {2727, 778, 272, 70, 94},
    {2728, 774, 272, 72, 96}, {2729, 772, 272, 74, 96},
    {2730, 770, 274, 76, 98}, {2731, 770, 276, 76, 98},
    {2732, 772, 278, 76, 98}, {2733, 776, 282, 76, 98},
    {2734, 784, 286, 76, 98}, {2735, 794, 290, 74, 94},
    {2736, 804, 292, 74, 94},
};
constexpr Box third[] = {
    {3177, 396, 566, 14, 14}, {3183, 396, 566, 14, 14},
    {3189, 394, 566, 14, 14}, {3193, 392, 566, 14, 14},
    {3197, 392, 564, 14, 14}, {3199, 392, 562, 14, 16},
    {3201, 390, 558, 14, 16}, {3205, 388, 556, 14, 16},
    {3209, 386, 554, 14, 16}, {3213, 384, 552, 14, 16},
    {3217, 384, 552, 14, 16}, {3222, 384, 552, 14, 16},
};

template <std::size_t N>
Box track(const Box (&boxes)[N], int n) {
    std::size_t i = 0;
    while (i + 1 < N && n >= boxes[i + 1].number) ++i;
    const auto left = boxes[i];
    if (i + 1 == N || n == left.number) return left;
    const auto right = boxes[i + 1];
    auto even = [&](int a, int b) {
        double value = a + (b - a) * double(n - left.number) / (right.number - left.number);
        return 2 * int(std::round(value / 2));
    };
    return {n, even(left.x, right.x), even(left.y, right.y),
            even(left.w, right.w), even(left.h, right.h)};
}

// Average blocks independently within each plane. The aerial view needs
// just one block because the shirt is only about fourteen pixels wide.
void mosaic(Box box, bool distant) {
    int offset = 0;
    for (int d : {1, 2, 2}) {
        int w = box.w / d, h = box.h / d, stride = width / d;
        auto *p = frame + offset + box.y / d * stride + box.x / d;
        int cols = distant ? 1 : std::min(4, box.w / 18);
        int rows = distant ? 1 : 4;
        for (int j = 0; j < rows; ++j) {
            for (int i = 0; i < cols; ++i) {
                int x0 = w * i / cols, x1 = w * (i + 1) / cols;
                int y0 = h * j / rows, y1 = h * (j + 1) / rows;
                int sum = 0;
                for (int y = y0; y < y1; ++y)
                    for (int x = x0; x < x1; ++x) sum += p[y * stride + x];
                int count = (x1 - x0) * (y1 - y0);
                int value = (sum + count / 2) / count;
                for (int y = y0; y < y1; ++y)
                    std::fill(p + y * stride + x0, p + y * stride + x1, value);
            }
        }
        offset += stride * (height / d);
    }
}

// Use the first aerial frame as the clean background. Feather the edges
// of the sloped line and the two distance labels over five source pixels.
void cover_distance(int n) {
    if (n == third[0].number) {
        std::memcpy(grass, frame, frame_size);
        return;
    }
    int offset = 0;
    for (int d : {1, 2, 2}) {
        for (int j = 196 / d; j < 264 / d; ++j) {
            for (int i = 498 / d; i < 956 / d; ++i) {
                double x = i * d + 0.5 * (d - 1), y = j * d + 0.5 * (d - 1);
                double baseline = 220.0 + (x - 522.0) * 0.042;
                double line = std::min({x - 516.0, 833.0 - x, 6.0 - std::abs(y - baseline)});
                double text = std::min({x - 734.0, 940.0 - x, y - 229.0, 256.0 - y});
                double alpha = std::clamp(1.0 + std::max(line, text) / 5.0, 0.0, 1.0);
                int k = offset + j * width / d + i;
                frame[k] = std::lround((1 - alpha) * frame[k] + alpha * grass[k]);
            }
        }
        offset += width * height / (d * d);
    }
}

void cover_label() {
    int offset = 0;
    for (int value : {58, 139, 121}) {
        int d = offset ? 2 : 1;
        for (int y = 32 / d; y < 90 / d; ++y)
            std::fill_n(frame + offset + y * width / d, 276 / d, value);
        offset += width * height / (d * d);
    }
}
}  // namespace

int main(int argc, char **argv) {
    if (argc != 2 || std::strlen(argv[1]) != 1 || argv[1][0] < '1' || argv[1][0] > '3')
        return 2;
    const int clip = argv[1][0] - '1';
    constexpr int start[] = {2110, 2601, 3083};
    constexpr int end[] = {2224, 2736, 3222};
    for (int n = start[clip]; n <= end[clip]; ++n) {
        if (std::fread(frame, 1, frame_size, stdin) != frame_size) return 1;
        cover_label();
        if (clip == 0 && n >= first[0].number) mosaic(track(first, n), false);
        if (clip == 1 && n >= second[0].number) mosaic(track(second, n), false);
        if (clip == 2 && n >= third[0].number) {
            cover_distance(n);
            mosaic(track(third, n), true);
        }
        if (std::fwrite(frame, 1, frame_size, stdout) != frame_size) return 1;
    }
    return std::fflush(stdout) != 0;
}
