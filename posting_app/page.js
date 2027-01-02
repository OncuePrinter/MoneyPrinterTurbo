"use strict";
const token = document.querySelector('meta[name="app-token"]').content;
const $ = (id) => document.getElementById(id);
const PLATFORM = { youtube: "YouTube", facebook: "Facebook" };
const STATE = {
  waiting: ["Waiting", ""], posting: ["Uploading now", ""], posted: ["Posted", "good"],
  scheduled: ["Scheduled", "good"], failed: ["Not posted", "bad"], unknown: ["Please check", "bad"],
};
let shownAccounts = "";
// One entry per video. A card is redrawn only when its own facts change, and
// what the person typed is carried over.
const cards = new Map();

// All text goes in as text, never as HTML.
function el(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

function say(text, bad = false) {
  $("message").textContent = text;
  $("message").className = "card " + (bad ? "bad" : "good");
}

async function call(path, data) {
  const options = { headers: { "X-App-Token": token } };
  if (data) Object.assign(options, { method: "POST", body: JSON.stringify(data) });
  let response;
  try {
    response = await fetch(path, options);
  } catch {
    throw new Error("The posting app is closed. Start it again, then reload this page.");
  }
  const answer = await response.json();
  if (!response.ok) throw new Error(answer.error);
  return answer;
}

async function act(name, data, done) {
  try {
    const answer = await call("/do/" + name, data);
    if (answer.message || done) say(answer.message || done, Boolean(answer.message));
    await refresh();
    return answer;
  } catch (error) {
    say(error.message, true);
    return null;
  }
}

const when = (seconds) => new Date(seconds * 1000).toLocaleString([], { dateStyle: "medium", timeStyle: "short" });
const same = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase();

function tick(text, checked) {
  const box = el("input", { type: "checkbox", checked });
  return [box, el("label", { className: "tick" }, box, text)];
}

function videoCard(video, state, draft) {
  const title = el("input", { value: draft ? draft.title.value : video.title });
  const description = el("textarea", { value: draft ? draft.description.value : video.description });
  const blocking = ["waiting", "posting", "posted", "scheduled", "unknown"];
  const choices = state.accounts.map((account) => {
    const earlier = state.history.find((p) => p.account === account.id && p.sha256 === video.sha256 && blocking.includes(p.state));
    const text = `${account.name} on ${PLATFORM[account.platform]}` + (earlier ? ` (${STATE[earlier.state][0].toLowerCase()})` : "");
    const [box, label] = tick(text, !earlier && same(account.name, video.channel));
    box.disabled = Boolean(earlier);
    return { account, box, label };
  });
  const time = el("input", { type: "datetime-local", value: draft ? draft.time.value : video.publish_at });
  const [madeWithAi, aiLabel] = tick("Made with AI (tells Facebook)", true);
  const [realisticAi, realLabel] = tick("Looks real but is AI (tells YouTube). Leave off for cartoons.", draft ? draft.realisticAi.checked : video.realistic_ai);
  const send = el("button", { className: "go", textContent: "Post" });
  const picks = () => choices.filter((c) => c.box.checked);
  const publishTime = () => (time.value ? new Date(time.value).getTime() / 1000 : null);
  const submit = async () => {
    send.disabled = true;
    const answer = await act("post", {
      file: video.file, sha256: video.sha256, title: title.value, description: description.value,
      accounts: picks().map((c) => c.account.id), publish_at: publishTime(),
      made_with_ai: madeWithAi.checked, realistic_ai: realisticAi.checked,
    }, "Started. Keep the app open until it says Posted or Scheduled.");
    if (!answer) send.disabled = false;
    return answer;
  };
  send.onclick = () => {
    const picked = picks();
    if (!title.value.trim()) return say("Add a title first.", true);
    if (!picked.length) return say("Tick where to post it.", true);
    const publishAt = publishTime();
    $("confirm-text").replaceChildren(
      el("p", {}, el("strong", { textContent: title.value })),
      ...picked.map((c) => el("p", { textContent: `${c.account.name} on ${PLATFORM[c.account.platform]}` })),
      el("p", { textContent: publishAt ? `Goes public ${when(publishAt)}` : "Goes public right away" }),
    );
    $("confirm-yes").onclick = () => {
      $("confirm").close();
      submit();
    };
    $("confirm").showModal();
  };
  const player = el("video", { controls: true, preload: "metadata", src: `/video?${new URLSearchParams({ file: video.file, token })}` });
  player.setAttribute("aria-label", video.title || video.file);
  const node = el("div", { className: "card video" }, player,
    el("div", {},
      el("p", { className: "soft file", textContent: video.file + (video.channel ? ` · for ${video.channel}` : "") }),
      el("label", {}, "Title", title),
      el("label", {}, "Description", description),
      el("div", { style: "margin-top:12px" }, ...(choices.length ? choices.map((c) => c.label) : [el("p", { className: "soft", textContent: "Connect an account below first." })])),
      el("label", {}, "When (leave empty to post right away)", time),
      aiLabel, realLabel,
      el("div", { className: "row" }, send)));
  return { node, title, description, time, realisticAi, picks, publishTime, submit };
}

function drawVideos(state) {
  const nodes = state.videos.map((video) => {
    const key = `${video.file}|${video.sha256}`;
    const posts = state.history.filter((p) => p.sha256 === video.sha256).map((p) => [p.id, p.state]);
    const facts = JSON.stringify([video, state.accounts, posts]);
    let entry = cards.get(key);
    if (!entry || entry.facts !== facts) {
      // A changed .json file replaces the text; anything else keeps the draft.
      const keep = entry && entry.source === JSON.stringify(video) ? entry.card : null;
      entry = { facts, source: JSON.stringify(video), card: videoCard(video, state, keep) };
      cards.set(key, entry);
    }
    return entry.card.node;
  });
  if (!nodes.length) nodes.push(empty("No videos here yet. Put .mp4 files in the folder above."));
  const current = [...$("videos").children];
  if (current.length !== nodes.length || nodes.some((node, i) => node !== current[i])) $("videos").replaceChildren(...nodes);
}

// Every video on the page that has a time and a ticked account, soonest first.
function planned() {
  return [...$("videos").children]
    .map((node) => [...cards.values()].find((entry) => entry.card.node === node)?.card)
    .filter((card) => card && card.publishTime() && card.picks().length)
    .sort((a, b) => a.publishTime() - b.publishTime());
}

$("schedule-all").onclick = () => {
  const plan = planned();
  if (!plan.length) return say("No video has both a time and a ticked account.", true);
  $("confirm-text").replaceChildren(...plan.map((card) => el("p", {},
    el("strong", { textContent: card.title.value }), el("br"),
    `${card.picks().map((c) => c.account.name).join(", ")} · ${when(card.publishTime())}`)));
  $("confirm-yes").onclick = async () => {
    $("confirm").close();
    const refused = [];
    for (const card of plan) {
      const answer = await card.submit();
      if (!answer || answer.message) refused.push(`${card.title.value}: ${$("message").textContent}`);
    }
    say(refused.length ? `Not scheduled: ${refused.join(" | ")}` : `Started ${plan.length} videos. Keep the app open until each says Scheduled.`, Boolean(refused.length));
  };
  $("confirm").showModal();
};

function accountCard(account) {
  const row = el("div", { className: "row" }, el("div", { className: "grow" }, el("strong", { textContent: account.name }), el("p", { className: "soft", textContent: PLATFORM[account.platform] })));
  if (account.platform === "youtube") {
    const choice = el("select", {}, el("option", { value: "", textContent: "Choose the audience", disabled: true }), el("option", { value: "no", textContent: "Not made for kids" }), el("option", { value: "yes", textContent: "Made for kids" }));
    choice.value = account.made_for_kids === true ? "yes" : account.made_for_kids === false ? "no" : "";
    choice.setAttribute("aria-label", `Audience of ${account.name}`);
    choice.onchange = () => act("audience", { id: account.id, made_for_kids: choice.value === "yes" }, "Saved.");
    row.append(el("div", { className: "grow" }, choice));
  }
  const remove = el("button", { textContent: "Disconnect" });
  remove.onclick = () => act("disconnect", { id: account.id }, `${account.name} is disconnected.`);
  row.append(remove);
  return el("div", { className: "card" }, row);
}

function historyCard(post) {
  const [label, tone] = STATE[post.state];
  const card = el("div", { className: "card" },
    el("strong", { className: tone, textContent: label }), ` · ${post.name} on ${PLATFORM[post.platform]}`,
    el("p", { textContent: post.title }),
    el("p", { className: "soft", textContent: post.publish_at ? `Goes public ${when(post.publish_at)}` : when(post.at) }));
  if (post.note) card.append(el("p", { textContent: post.note }));
  if (post.url) card.append(el("a", { href: post.url, target: "_blank", rel: "noreferrer", textContent: post.url }));
  if (post.state === "unknown") {
    const button = el("button", { textContent: "I checked, it is not there" });
    button.onclick = () => act("not-posted", { id: post.id }, "You can post it again now.");
    card.append(el("div", { className: "row" }, button));
  }
  return card;
}

const empty = (text) => el("p", { className: "soft", textContent: text });

async function refresh() {
  const state = await call("/state");
  $("folder").textContent = state.folder;
  $("google-ready").hidden = !state.google_ready;
  $("google-connect").disabled = !state.google_ready;
  $("history").replaceChildren(...(state.history.length ? state.history.map(historyCard) : [empty("Nothing posted yet.")]));
  drawVideos(state);
  const accounts = JSON.stringify(state.accounts);
  if (accounts !== shownAccounts) {
    shownAccounts = accounts;
    $("accounts").replaceChildren(...(state.accounts.length ? state.accounts.map(accountCard) : [empty("None yet. Use the two boxes below.")]));
  }
}

$("confirm-no").onclick = () => $("confirm").close();
$("google-key").onchange = async (event) => {
  const file = event.target.files[0];
  if (file) await act("google-key", { text: await file.text() }, "Google key saved. Now connect a channel.");
  event.target.value = "";
};
$("google-save").onclick = async () => {
  const answer = await act("google-key", { id: $("google-id").value, secret: $("google-secret").value }, "Google key saved. Now connect a channel.");
  if (answer) for (const id of ["google-id", "google-secret"]) $(id).value = "";
};
$("google-connect").onclick = async () => {
  const answer = await act("google-begin", {});
  if (answer) window.open(answer.url, "_blank", "noopener");
};
$("fb-connect").onclick = async () => {
  const answer = await act("facebook-connect", { app_id: $("fb-id").value, app_secret: $("fb-secret").value, token: $("fb-token").value }, "Facebook is connected.");
  if (answer) for (const id of ["fb-id", "fb-secret", "fb-token"]) $(id).value = "";
};

refresh().catch((error) => say(error.message, true));
setInterval(() => refresh().catch(() => {}), 4000);
