// Seeded pseudo-random number generator.
// Used for deterministic procedural generation of level content.
// Same seed always produces the same sequence of numbers.
export function seededRandom(seed) {
    let s = seed % 2147483647;
    if (s <= 0) s += 2147483646;
    return function () {
        s = (s * 16807) % 2147483647;
        return (s - 1) / 2147483646;
    };
}

// Convenience: pick a random item from an array.
export function pick(rng, arr) {
    return arr[Math.floor(rng() * arr.length)];
}

// Convenience: random integer in [min, max).
export function randInt(rng, min, max) {
    return min + Math.floor(rng() * (max - min));
}