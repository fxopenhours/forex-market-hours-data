#!/usr/bin/env node
/** Print whether spot forex is open and which sessions are active now. */

const fs = require("fs");
const path = require("path");

const data = JSON.parse(
  fs.readFileSync(path.join(__dirname, "..", "sessions.json"), "utf8")
);

function zonedParts(date, timeZone) {
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone,
    weekday: "short",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  }).formatToParts(date);
  const map = Object.fromEntries(parts.map((part) => [part.type, part.value]));
  return {
    weekday: map.weekday,
    minutes: Number(map.hour) * 60 + Number(map.minute),
  };
}

function marketWeekOpen(date) {
  const ny = zonedParts(date, "America/New_York");
  if (ny.weekday === "Sat") return false;
  if (ny.weekday === "Sun" && ny.minutes < 17 * 60) return false;
  if (ny.weekday === "Fri" && ny.minutes >= 17 * 60) return false;
  return true;
}

function sessionOpen(session, date) {
  const local = zonedParts(date, session.ianaTimezone);
  if (local.weekday === "Sat" || local.weekday === "Sun") return false;
  const [openH, openM] = session.localOpen.split(":").map(Number);
  const [closeH, closeM] = session.localClose.split(":").map(Number);
  return local.minutes >= openH * 60 + openM && local.minutes < closeH * 60 + closeM;
}

const now = new Date();
const weekOpen = marketWeekOpen(now);
console.log(`UTC now: ${now.toISOString()}`);
console.log(`Forex week open: ${weekOpen}`);
if (!weekOpen) {
  console.log("Spot forex is closed until Sunday 17:00 America/New_York.");
  process.exit(0);
}
const active = [];
for (const session of data.sessions) {
  const open = sessionOpen(session, now);
  console.log(`${session.name}: ${open ? "OPEN" : "closed"}`);
  if (open) active.push(session.name);
}
console.log("Active sessions:", active.join(", ") || "none");
