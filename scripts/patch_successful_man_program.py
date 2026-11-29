import os
import re

INDEX_PATH = os.path.join("docs", "index.html")
SW_PATH = os.path.join("docs", "sw.js")


def validate_js_syntax(code):
    i = 0
    n = len(code)
    line = 1
    stack = []
    state = "NORMAL"
    last_significant_char = ""
    str_start_line = 1
    regex_line = 1
    in_char_class = False

    while i < n:
        ch = code[i]
        nxt = code[i + 1] if i + 1 < n else ""

        if state == "NORMAL":
            if ch == "\n":
                line += 1
                i += 1
                continue
            if ch.isspace():
                i += 1
                continue
            if ch == "/" and nxt == "/":
                state = "LINE_COMMENT"
                i += 2
                continue
            if ch == "/" and nxt == "*":
                state = "BLOCK_COMMENT"
                i += 2
                continue
            if ch == "'":
                state = "SQ"
                str_start_line = line
                i += 1
                continue
            if ch == '"':
                state = "DQ"
                str_start_line = line
                i += 1
                continue
            if ch == "`":
                state = "TPL"
                i += 1
                continue
            if ch == "/" and last_significant_char in ("", "(", "[", "{", ",", ";", "=", ":", "!", "&", "|", "?", "+", "-", "*", "%", "~", "^", "<", ">"):
                state = "REGEX"
                regex_line = line
                in_char_class = False
                i += 1
                continue
            if ch in "{([":
                stack.append((ch, line))
                last_significant_char = ch
                i += 1
                continue
            if ch in "})]":
                if not stack:
                    raise SyntaxError(f"Unmatched closing '{ch}' at line {line}")
                top, open_line = stack.pop()
                if top == "${" and ch == "}":
                    state = "TPL"
                    i += 1
                    continue
                expected = {"{": "}", "(": ")", "[": "]"}[top]
                if ch != expected:
                    raise SyntaxError(f"Mismatched '{ch}' at line {line}; expected '{expected}' for '{top}' opened at line {open_line}")
                last_significant_char = ch
                i += 1
                continue
            last_significant_char = ch
            i += 1
        elif state == "LINE_COMMENT":
            if ch == "\n":
                line += 1
                state = "NORMAL"
            i += 1
        elif state == "BLOCK_COMMENT":
            if ch == "\n":
                line += 1
            elif ch == "*" and nxt == "/":
                state = "NORMAL"
                i += 2
                continue
            i += 1
        elif state == "SQ":
            if ch == "\\":
                i += 2
                continue
            if ch == "\n":
                raise SyntaxError(f"Unterminated single-quoted string starting at line {str_start_line}")
            if ch == "'":
                state = "NORMAL"
                last_significant_char = "'"
            i += 1
        elif state == "DQ":
            if ch == "\\":
                i += 2
                continue
            if ch == "\n":
                raise SyntaxError(f"Unterminated double-quoted string starting at line {str_start_line}")
            if ch == '"':
                state = "NORMAL"
                last_significant_char = '"'
            i += 1
        elif state == "TPL":
            if ch == "\\":
                i += 2
                continue
            if ch == "\n":
                line += 1
                i += 1
                continue
            if ch == "$" and nxt == "{":
                stack.append(("${", line))
                state = "NORMAL"
                last_significant_char = "{"
                i += 2
                continue
            if ch == "`":
                state = "NORMAL"
                last_significant_char = "`"
            i += 1
        elif state == "REGEX":
            if ch == "\\":
                i += 2
                continue
            if ch == "\n":
                raise SyntaxError(f"Unterminated regex literal at line {regex_line}")
            if ch == "[":
                in_char_class = True
            elif ch == "]":
                in_char_class = False
            elif ch == "/" and not in_char_class:
                state = "NORMAL"
                last_significant_char = "/"
            i += 1

    if state != "NORMAL":
        raise SyntaxError(f"Unclosed state {state} at EOF (line {line})")
    if stack:
        raise SyntaxError(f"Unclosed delimiters at EOF: {stack}")


def main():
    if not os.path.exists(INDEX_PATH):
        raise FileNotFoundError(f"Could not find {INDEX_PATH}. Run from repository root.")

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Inject "The Successful Man" Fajr-to-Isha & Omega Pillars Standard Matrix into Faith & Salat Path tab
    sm_card_html = r"""      <!-- THE SUCCESSFUL MAN × FAJR-TO-ISHA SALAT × OMEGA PILLARS ALIGNMENT ENGINE -->
      <div class="bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-amber-700/50 rounded-2xl p-6 space-y-4 shadow-xl">
        <div class="flex flex-col lg:flex-row justify-between items-start lg:items-center gap-3 border-b border-slate-800 pb-3">
          <div>
            <span class="text-[10px] font-bold uppercase tracking-wider text-amber-400 flex items-center gap-1.5">
              <i data-lucide="compass" class="w-3.5 h-3.5"></i> Unified Leadership &amp; Spiritual Operating System
            </span>
            <h3 class="text-base font-extrabold text-white mt-0.5">The Successful Man Daily Standards &times; Fajr–Isha &times; Omega 4 Pillars</h3>
            <p class="text-xs text-slate-400 mt-0.5">Synchronizes daily self-mastery, goal horizons, and non-negotiable standards across your 5 daily prayers and Manhood, Scholarship, Perseverance, &amp; Uplift.</p>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <button type="button" onclick="seedSuccessfulManPillarsToVault()" class="px-3.5 py-2 bg-slate-950 hover:bg-slate-800 border border-amber-600/60 text-amber-300 font-bold rounded-xl text-xs transition flex items-center gap-1.5">
              <i data-lucide="book-open-check" class="w-3.5 h-3.5"></i> Seed 5 Pillars to Study Vault
            </button>
            <button type="button" onclick="pushSuccessfulManCadenceToCalendar()" class="px-3.5 py-2 bg-amber-400 hover:bg-amber-300 text-slate-950 font-extrabold rounded-xl text-xs transition flex items-center gap-1.5 shadow">
              <i data-lucide="calendar-check" class="w-3.5 h-3.5"></i> Sync Cadence &amp; Rule of 3
            </button>
          </div>
        </div>

        <!-- Goal Horizons Strip (Short / Mid / Long Term) -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
          <div class="p-3.5 bg-slate-950 rounded-xl border border-slate-800 space-y-1">
            <span class="text-[10px] font-bold uppercase text-emerald-400 block">30-Day Sprint Horizon (Scholarship &amp; HRV)</span>
            <input type="text" id="sm-goal-30d" onchange="saveSuccessfulManGoals()" value="Complete Doctoral Literature Matrix &amp; rebound WHOOP HRV above 21 ms" class="w-full bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5 text-slate-200 focus:outline-none focus:border-amber-500">
          </div>
          <div class="p-3.5 bg-slate-950 rounded-xl border border-slate-800 space-y-1">
            <span class="text-[10px] font-bold uppercase text-sky-400 block">90-Day Quarter Horizon (Manhood &amp; Recomp)</span>
            <input type="text" id="sm-goal-90d" onchange="saveSuccessfulManGoals()" value="Drop below 222 lb while preserving 161.8+ lb muscle &amp; mastering Omega Vault" class="w-full bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5 text-slate-200 focus:outline-none focus:border-amber-500">
          </div>
          <div class="p-3.5 bg-slate-950 rounded-xl border border-slate-800 space-y-1">
            <span class="text-[10px] font-bold uppercase text-purple-400 block">1–3 Year Legacy Horizon (Uplift &amp; Doctorate)</span>
            <input type="text" id="sm-goal-legacy" onchange="saveSuccessfulManGoals()" value="Defend Doctoral Dissertation, lead family with Ihsan, &amp; execute community Uplift" class="w-full bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5 text-slate-200 focus:outline-none focus:border-amber-500">
          </div>
        </div>

        <!-- 5 Prayer-Anchored Daily Standards Checklist -->
        <div id="sm-salat-pillars-grid" class="grid grid-cols-1 md:grid-cols-5 gap-3 text-xs"></div>
      </div>"""

    target_salat_anchor = """        <!-- Authentic Qari Quran Recitation Player (AlQuran Cloud CDN) -->"""
    assert target_salat_anchor in html, "Could not locate Qari player anchor in docs/index.html"
    if 'id="sm-salat-pillars-grid"' not in html:
        html = html.replace(
            target_salat_anchor,
            sm_card_html + "\n\n" + target_salat_anchor,
            1,
        )

    # 2. Add "Load Successful Man Daily Audit" button right beside "Load CBT Sabr Audit" in Journal & Focus Coping
    old_cbt_btn = r"""          <button type="button" onclick="loadCbtTemplate()" class="px-3 py-1.5 bg-slate-950 hover:bg-slate-800 border border-emerald-700/60 text-emerald-300 rounded-lg text-xs font-semibold transition flex items-center gap-1.5">
            <i data-lucide="shield-alert" class="w-3.5 h-3.5"></i> Load CBT Sabr Audit
          </button>"""

    new_cbt_btn = r"""          <div class="flex flex-wrap gap-2">
            <button type="button" onclick="loadSuccessfulManAuditTemplate()" class="px-3 py-1.5 bg-slate-950 hover:bg-slate-800 border border-amber-600/60 text-amber-300 rounded-lg text-xs font-semibold transition flex items-center gap-1.5">
              <i data-lucide="compass" class="w-3.5 h-3.5"></i> Load Successful Man Audit
            </button>
            <button type="button" onclick="loadCbtTemplate()" class="px-3 py-1.5 bg-slate-950 hover:bg-slate-800 border border-emerald-700/60 text-emerald-300 rounded-lg text-xs font-semibold transition flex items-center gap-1.5">
              <i data-lucide="shield-alert" class="w-3.5 h-3.5"></i> Load CBT Sabr Audit
            </button>
          </div>"""

    if "loadSuccessfulManAuditTemplate()" not in html and old_cbt_btn in html:
        html = html.replace(old_cbt_btn, new_cbt_btn, 1)

    # 3. Inject JavaScript Engine for The Successful Man × Fajr–Isha × Omega 4 Pillars
    sm_js = r"""    // THE SUCCESSFUL MAN × FAJR-TO-ISHA SALAT × OMEGA 4 PILLARS ALIGNMENT ENGINE
    window.SUCCESSFUL_MAN_SALAT_PILLARS = [
      {
        id: 'fajr',
        salat: 'Fajr & Dawn',
        omegaPillar: 'Manhood & Spiritual Sovereignty',
        smStandard: 'Win the First Hour (Niyyah, Hydration & Vision)',
        action: 'Pray Fajr on time, drink 24 oz electrolytes, review 30/90-day horizons, and lock in today’s Rule of 3 non-negotiables before checking any screen.',
        badgeColor: 'text-emerald-300 bg-emerald-950 border-emerald-800'
      },
      {
        id: 'dhuhr',
        salat: 'Post-Fajr &rarr; Dhuhr',
        omegaPillar: 'Scholarship (Deep Intellectual Craft)',
        smStandard: 'Unbroken Deep Work + 11:30 AM Inbox Batch',
        action: 'Execute 50:10 Ultradian doctoral synthesis & Literature Matrix extraction; open email/messages strictly during the 11:30 AM pre-Dhuhr window.',
        badgeColor: 'text-sky-300 bg-sky-950 border-sky-800'
      },
      {
        id: 'asr',
        salat: 'Dhuhr &rarr; Asr',
        omegaPillar: 'Perseverance (Biometric-Gated Strength)',
        smStandard: 'Disciplined Physical Execution & Composure',
        action: 'Complete WHOOP-gated Upper/Lower Hypertrophy or Zone 2 aerobic session; maintain composed Stoic/Sabr posture under afternoon friction.',
        badgeColor: 'text-amber-300 bg-amber-950 border-amber-800'
      },
      {
        id: 'maghrib',
        salat: 'Asr &rarr; Maghrib',
        omegaPillar: 'Uplift (Brotherhood, Mentorship & Service)',
        smStandard: '4:30 PM Final Inbox Sweep & Community Impact',
        action: 'Close out work/service communications at 4:30 PM, sharpen Omega Seeker & heritage readiness, and invest energy into mentorship and uplift.',
        badgeColor: 'text-purple-300 bg-purple-950 border-purple-800'
      },
      {
        id: 'isha',
        salat: 'Maghrib &rarr; Isha',
        omegaPillar: 'Manhood & Household Leadership',
        smStandard: 'Digital Sunset, Family Presence & Muhasabah',
        action: 'Dim lights after sunset (+3.2 ms HRV driver), lead family dinner/presence screen-free, recite Surah Al-Mulk, and seal daily Muhasabah audit.',
        badgeColor: 'text-rose-300 bg-rose-950 border-rose-800'
      }
    ];

    function renderSuccessfulManAlignment() {
      const grid = document.getElementById('sm-salat-pillars-grid');
      if (!grid) return;

      const today = getTodayIsoDate();
      const checks = (window.userAppState.smDailyChecks && window.userAppState.smDailyChecks[today]) || {};
      const goals = window.userAppState.smGoals || {};

      const g30 = document.getElementById('sm-goal-30d');
      const g90 = document.getElementById('sm-goal-90d');
      const gLeg = document.getElementById('sm-goal-legacy');
      if (g30 && goals.d30) g30.value = goals.d30;
      if (g90 && goals.d90) g90.value = goals.d90;
      if (gLeg && goals.legacy) gLeg.value = goals.legacy;

      grid.innerHTML = window.SUCCESSFUL_MAN_SALAT_PILLARS.map(p => {
        const done = !!checks[p.id];
        return `
          <div class="p-3.5 rounded-xl border transition flex flex-col justify-between space-y-2.5 ${done ? 'bg-emerald-950/20 border-emerald-700/60' : 'bg-slate-950 border-slate-800'}">
            <div class="space-y-1.5">
              <div class="flex justify-between items-center gap-1">
                <span class="text-[10px] font-mono font-bold text-amber-300">${p.salat}</span>
                <input type="checkbox" ${done ? 'checked' : ''} onchange="toggleSuccessfulManPillar('${p.id}')" class="w-4 h-4 rounded border-slate-700 bg-slate-900 text-amber-400" title="Mark Window Standard Complete">
              </div>
              <span class="inline-block text-[9px] font-bold uppercase px-2 py-0.5 rounded border ${p.badgeColor}">${p.omegaPillar}</span>
              <h4 class="font-bold text-white text-xs leading-snug">${p.smStandard}</h4>
              <p class="text-[11px] text-slate-400 leading-relaxed">${p.action}</p>
            </div>
            <div class="pt-1 border-t border-slate-800/80 flex justify-between items-center text-[10px]">
              <span class="${done ? 'text-emerald-400 font-bold' : 'text-slate-500'}">${done ? 'Standard Kept' : 'Active Window'}</span>
              <span class="font-mono text-slate-500">Ihsan</span>
            </div>
          </div>
        `;
      }).join('');
    }

    window.toggleSuccessfulManPillar = async function(pillarId) {
      const today = getTodayIsoDate();
      window.userAppState.smDailyChecks = window.userAppState.smDailyChecks || {};
      window.userAppState.smDailyChecks[today] = window.userAppState.smDailyChecks[today] || {};
      window.userAppState.smDailyChecks[today][pillarId] = !window.userAppState.smDailyChecks[today][pillarId];
      renderSuccessfulManAlignment();
      await pushCloudUserData();
    };

    window.saveSuccessfulManGoals = async function() {
      window.userAppState.smGoals = {
        d30: (document.getElementById('sm-goal-30d')?.value || '').trim(),
        d90: (document.getElementById('sm-goal-90d')?.value || '').trim(),
        legacy: (document.getElementById('sm-goal-legacy')?.value || '').trim()
      };
      await pushCloudUserData();
    };

    window.seedSuccessfulManPillarsToVault = async function() {
      window.userAppState.knowledgeVault = window.userAppState.knowledgeVault || [];
      const today = getTodayIsoDate();
      let added = 0;

      window.SUCCESSFUL_MAN_SALAT_PILLARS.forEach((p, idx) => {
        const title = `The Successful Man (${p.salat}): ${p.smStandard}`;
        if (window.userAppState.knowledgeVault.some(v => v.title === title)) return;
        const body = `${p.salat} Anchor — Omega Pillar: ${p.omegaPillar}. Standard: ${p.smStandard}. Daily Execution Protocol: ${p.action}`;
        const distilled = distillTextToMicroSession(title, body);
        window.userAppState.knowledgeVault.unshift({
          id: 'kv_sm_' + Date.now() + '_' + idx,
          title,
          domain: 'Personal Mastery & Faith',
          resourceFormat: 'Structured Leadership Program',
          author: 'The Successful Man × Omega × Salat Cadence',
          sectionRef: `${p.salat} • ${p.omegaPillar}`,
          researchGap: 'Translate daily character standard into measurable biometric & spiritual consistency.',
          duration: '10-Min Daily Calibration',
          type: 'Mastery & Leadership • Fajr–Isha Cadence',
          takeaway: distilled.takeaway,
          content: body,
          microSteps: distilled.microSteps,
          quiz: distilled.quiz,
          masteryLevel: 0,
          nextReviewDate: today,
          quizScore: null,
          date: today
        });
        added++;
      });

      renderAllUI();
      await pushCloudUserData();
      alert(added > 0
        ? `Added ${added} Successful Man × Salat × Omega modules to your Knowledge Vault with Audio/Video & 3Q Recall quizzes!`
        : 'All 5 Successful Man × Salat × Omega modules are already in your Knowledge Vault.');
    };

    window.pushSuccessfulManCadenceToCalendar = async function() {
      window.userAppState.calendarEvents = window.userAppState.calendarEvents || [];
      window.userAppState.tasks = window.userAppState.tasks || [];

      window.SUCCESSFUL_MAN_SALAT_PILLARS.forEach(p => {
        const evTitle = `[${p.salat}] ${p.smStandard} (${p.omegaPillar})`;
        if (!window.userAppState.calendarEvents.some(e => e.title === evTitle)) {
          window.userAppState.calendarEvents.unshift({
            id: 'ev_sm_' + Date.now() + '_' + p.id,
            title: evTitle,
            time: p.salat
          });
        }
      });

      const g30 = (document.getElementById('sm-goal-30d')?.value || '').trim();
      if (g30 && !window.userAppState.tasks.some(t => t.title.includes(g30))) {
        window.userAppState.tasks.unshift({
          id: 't_sm_' + Date.now(),
          title: `[Successful Man Non-Negotiable] ${g30}`,
          completed: false
        });
      }

      renderAllUI();
      await pushCloudUserData();
      switchTab('tab-calendar');
      alert('Synced your 5 Fajr-to-Isha Successful Man & Omega Pillar blocks to Calendar & Duties!');
    };

    window.loadSuccessfulManAuditTemplate = function() {
      const today = getTodayIsoDate();
      const checks = (window.userAppState.smDailyChecks && window.userAppState.smDailyChecks[today]) || {};
      const keptCount = Object.values(checks).filter(Boolean).length;
      const template = `[The Successful Man × Salat × Omega Daily Audit — ${today} (${keptCount}/5 Pillars Kept)]\n1. Fajr & Manhood (Did I win the first hour before touching feeds?):\n> \n\n2. Dhuhr & Scholarship (Did I protect my deep doctoral/work block & 11:30 AM email batch?):\n> \n\n3. Asr & Perseverance (Did I honor my WHOOP recovery gate & stay composed under friction?):\n> \n\n4. Maghrib & Uplift (Who did I serve, mentor, or uplift today?):\n> \n\n5. Isha & Muhasabah (Did I dim lights after sunset & lead my household with Ihsan?):\n> `;
      const el = document.getElementById('muhasabah-notes');
      if (el) {
        el.value = el.value ? el.value + '\n\n' + template : template;
        el.focus();
      }
    };"""

    if "window.SUCCESSFUL_MAN_SALAT_PILLARS =" not in html:
        html = html.replace(
            "    // Interactive 3Q Active-Recall Quiz Handlers",
            sm_js + "\n\n    // Interactive 3Q Active-Recall Quiz Handlers",
            1,
        )

    # 4. Call renderSuccessfulManAlignment() inside renderAllUI()
    if "renderSuccessfulManAlignment();" not in html:
        html = html.replace(
            "      renderAdaptiveWorkoutsTab();",
            "      renderAdaptiveWorkoutsTab();\n      renderSuccessfulManAlignment();",
            1,
        )

    # Validate JS syntax and all onclick handlers before writing
    script_match = re.search(r"<script>\s*(.*?)\s*</script>", html, re.DOTALL)
    assert script_match, "Missing inline <script> block"
    validate_js_syntax(script_match.group(1))

    onclicks = set(re.findall(r'onclick="([a-zA-Z0-9_]+)\(', html))
    missing = [fn for fn in sorted(onclicks) if f"window.{fn}" not in html and f"function {fn}" not in html]
    assert not missing, f"Missing JS handlers: {missing}"

    with open(INDEX_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

    if os.path.exists(SW_PATH):
        with open(SW_PATH, "r", encoding="utf-8") as f:
            sw = f.read()
        sw = re.sub(r"hive-alignment-ota-v\d+", "hive-alignment-ota-v9", sw)
        with open(SW_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(sw)

    print(f"Successfully integrated The Successful Man × Fajr–Isha Salat × Omega 4 Pillars module! ({len(onclicks)} button handlers verified)")


if __name__ == "__main__":
    main()
