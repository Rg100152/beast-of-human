// 100 level definitions for BEAST OF HUMAN.
// Each level has a unique theme, background, zombie set and difficulty.

const THEMES = [
    'dead-forest',        // 1-10
    'haunted-graveyard',  // 11-20
    'dark-woods',         // 21-30
    'blood-swamp',        // 31-40
    'ruined-village',     // 41-50
    'frozen-wasteland',   // 51-60
    'burning-city',       // 61-70
    'underground-crypt',  // 71-80
    'nightmare-realm',    // 81-90
    'chaos-dimension',    // 91-100
];

const THEME_BACKGROUNDS = {
    'dead-forest':        ['assets/backgrounds/dead-forest-01.png','assets/backgrounds/dead-forest-02.png','assets/backgrounds/dead-forest-03.png'],
    'haunted-graveyard':  ['assets/backgrounds/haunted-graveyard-01.png','assets/backgrounds/haunted-graveyard-02.png','assets/backgrounds/haunted-graveyard-03.png'],
    'dark-woods':         ['assets/backgrounds/dark-woods-01.png','assets/backgrounds/dark-woods-02.png','assets/backgrounds/dark-woods-03.png'],
    'blood-swamp':        ['assets/backgrounds/blood-swamp-01.png','assets/backgrounds/blood-swamp-02.png','assets/backgrounds/blood-swamp-03.png'],
    'ruined-village':     ['assets/backgrounds/ruined-village-01.png','assets/backgrounds/ruined-village-02.png','assets/backgrounds/ruined-village-03.png'],
    'frozen-wasteland':   ['assets/backgrounds/frozen-wasteland-01.png','assets/backgrounds/frozen-wasteland-02.png','assets/backgrounds/frozen-wasteland-03.png'],
    'burning-city':       ['assets/backgrounds/burning-city-01.png','assets/backgrounds/burning-city-02.png','assets/backgrounds/burning-city-03.png'],
    'underground-crypt':  ['assets/backgrounds/underground-crypt-01.png','assets/backgrounds/underground-crypt-02.png','assets/backgrounds/underground-crypt-03.png'],
    'nightmare-realm':    ['assets/backgrounds/nightmare-realm-01.png','assets/backgrounds/nightmare-realm-02.png','assets/backgrounds/nightmare-realm-03.png'],
    'chaos-dimension':    ['assets/backgrounds/chaos-dimension-01.png','assets/backgrounds/chaos-dimension-02.png','assets/backgrounds/chaos-dimension-03.png'],
};

const MOON_BY_THEME = {
    'dead-forest': 'full',
    'haunted-graveyard': 'half',
    'dark-woods': 'crescent',
    'blood-swamp': 'blood',
    'ruined-village': 'new',
    'frozen-wasteland': 'eclipse',
    'burning-city': 'blood',
    'underground-crypt': 'new',
    'nightmare-realm': 'crescent',
    'chaos-dimension': 'full',
};

export function zombieTypesForLevel(level) {
    const types = ['normal'];
    if (level >= 3) types.push('fast');
    if (level >= 5) types.push('brute');
    if (level >= 8) types.push('armored');
    if (level >= 11) types.push('ghost');
    if (level >= 14) types.push('boss');
    return types;
}

export const LEVELS = Array.from({ length: 100 }, (_, i) => {
    const level = i + 1;
    const theme = THEMES[Math.floor((level - 1) / 10)];
    return {
        id: level,
        name: `Level ${level}`,
        theme: theme,
        moonPhase: MOON_BY_THEME[theme],
        background: `assets/backgrounds/level-${String(level).padStart(3, '0')}.png`,
        zombieTypes: zombieTypesForLevel(level),
        killTarget: 10 + Math.floor(level * 2.5),
        spawnRate: Math.max(400, 1600 - level * 12),
        zombieSpeed: 0.8 + (level * 0.015),
        rewardGems: 5 + Math.floor(level / 5),
    };
});

export default LEVELS;