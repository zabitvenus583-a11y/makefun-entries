// Level definitions: which differences are active, and the palette of the scene.
// Coordinates are in scene space (760 x 520) and shared by both panels.
export const SCENE_W = 760;
export const SCENE_H = 520;

// Every difference the painter knows how to toggle. `label` is shown after a find.
export const DIFFERENCES = {
  moonCrater:  { x: 648, y: 74,  r: 34, label: "An extra crater on the moon" },
  bigStar:     { x: 512, y: 58,  r: 30, label: "The brightest star is gone" },
  lighthouse:  { x: 119, y: 164, r: 40, label: "The lighthouse lamp went dark" },
  sail:        { x: 352, y: 322, r: 46, label: "The big sail changed colour" },
  window:      { x: 635, y: 398, r: 32, label: "A harbour window went dark" },
  cat:         { x: 452, y: 462, r: 34, label: "The pier cat wandered off" },
  flag:        { x: 576, y: 309, r: 34, label: "The rooftop flag changed" },
  lantern:     { x: 238, y: 420, r: 32, label: "A pier lantern is missing" },
  sign:        { x: 689, y: 436, r: 34, label: "The signpost arrow flipped" },
  fish:        { x: 196, y: 392, r: 34, label: "The jumping fish vanished" },
  birds:       { x: 420, y: 110, r: 38, label: "One bird left the flock" },
  awning:      { x: 512, y: 420, r: 40, label: "The market awning lost a stripe" },
};

export const LEVELS = [
  {
    id: 1, name: "Harbour Dusk", timeBonus: 180,
    blurb: "Five changes hide in the evening harbour.",
    diffs: ["sail", "cat", "lighthouse", "window", "flag"],
    palette: { skyTop: "#2b3a67", skyMid: "#7a5c8e", skyLow: "#e8906f", sea: "#274b6d", seaHi: "#3d7296", hill: "#3c4a63", snow: "#e8eef7" },
  },
  {
    id: 2, name: "Lantern Night", timeBonus: 240,
    blurb: "Seven changes, and the lamps make decoys of themselves.",
    diffs: ["moonCrater", "bigStar", "sail", "lantern", "sign", "fish", "awning"],
    palette: { skyTop: "#101a38", skyMid: "#2c3a66", skyLow: "#5d6fa8", sea: "#16283f", seaHi: "#2a4a6b", hill: "#232f47", snow: "#dfe8f5" },
  },
  {
    id: 3, name: "Storm Dawn", timeBonus: 300,
    blurb: "Nine changes under a bruised sky. The cat is back. Probably.",
    diffs: ["moonCrater", "bigStar", "lighthouse", "sail", "window", "cat", "lantern", "birds", "awning"],
    palette: { skyTop: "#3a3f5c", skyMid: "#8e6a7a", skyLow: "#f2b880", sea: "#2e4a5e", seaHi: "#4d7d94", hill: "#474a5e", snow: "#f4f0e6" },
  },
];
