import json

# Load translations
with open("manager/translations.json", "r", encoding="utf-8") as f:
    translations = f.read()

html_content = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Evolution GO Manager</title>

    <script>
      // Injection of translations
      window.__translations = {translations};

      // Injection of dynamic translator helper
      window.__tr = function(text) {{
        if (!text) return text;
        var lang = localStorage.getItem("evo_lang") || "pt";
        if (lang === "pt") return text;
        var dict = window.__translations;
        if (dict && dict[text] && dict[text][lang]) {{
          return dict[text][lang];
        }}
        return text;
      }};

      // Set dynamically page title
      document.title = window.__tr("Evolution GO Manager");

      // Set dynamically HTML lang
      var activeLang = localStorage.getItem("evo_lang") || "pt";
      document.documentElement.setAttribute("lang", activeLang === "pt" ? "pt-BR" : activeLang);
    </script>

    <script type="module" crossorigin src="/assets/index-B7iM18f_.js"></script>
    <link rel="stylesheet" crossorigin href="/assets/index-B6NZfWVh.css">
  </head>
  <body>
    <!-- Floating Language Dropdown Selector -->
    <div id="evo-lang-selector" class="fixed top-4 right-4 z-[9999] text-sm">
      <button id="evo-lang-btn" class="flex items-center gap-2 bg-background/95 hover:bg-accent border border-input text-foreground px-3 py-1.5 rounded-lg shadow-md cursor-pointer transition-all font-medium">
        <span id="evo-current-lang">🌐 Português</span>
        <svg class="h-4 w-4 text-muted-foreground transition-transform" id="evo-lang-chevron" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" style="transition: transform 0.2s;">
          <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
        </svg>
      </button>
      <div id="evo-lang-dropdown" class="hidden absolute right-0 mt-2 w-36 bg-popover border border-border text-popover-foreground rounded-lg shadow-lg overflow-hidden z-[9999]">
        <button data-lang="pt" class="w-full text-left px-4 py-2 hover:bg-accent hover:text-accent-foreground transition-colors font-medium flex items-center justify-between">
          Português
        </button>
        <button data-lang="en" class="w-full text-left px-4 py-2 hover:bg-accent hover:text-accent-foreground transition-colors font-medium flex items-center justify-between">
          English
        </button>
        <button data-lang="id" class="w-full text-left px-4 py-2 hover:bg-accent hover:text-accent-foreground transition-colors font-medium flex items-center justify-between">
          Indonesia
        </button>
      </div>
    </div>

    <script>
      (function() {{
        var langNames = {{
          "pt": "🌐 Português",
          "en": "🌐 English",
          "id": "🌐 Indonesia"
        }};
        var activeLang = localStorage.getItem("evo_lang") || "pt";

        // Update current selected language text representation
        var currentLangEl = document.getElementById("evo-current-lang");
        if (currentLangEl) {{
          currentLangEl.textContent = langNames[activeLang] || langNames["pt"];
        }}

        var btn = document.getElementById("evo-lang-btn");
        var dropdown = document.getElementById("evo-lang-dropdown");
        var chevron = document.getElementById("evo-lang-chevron");

        if (btn && dropdown) {{
          btn.addEventListener("click", function(e) {{
            e.stopPropagation();
            var isHidden = dropdown.classList.contains("hidden");
            if (isHidden) {{
              dropdown.classList.remove("hidden");
              chevron.style.transform = "rotate(180deg)";
            }} else {{
              dropdown.classList.add("hidden");
              chevron.style.transform = "";
            }}
          }});

          document.addEventListener("click", function() {{
            dropdown.classList.add("hidden");
            chevron.style.transform = "";
          }});

          // Setup selection and highlighting
          var options = dropdown.querySelectorAll("button[data-lang]");
          options.forEach(function(opt) {{
            var optLang = opt.getAttribute("data-lang");
            if (optLang === activeLang) {{
              opt.classList.add("bg-accent", "text-accent-foreground");
            }}
            opt.addEventListener("click", function(e) {{
              e.stopPropagation();
              var newLang = this.getAttribute("data-lang");
              localStorage.setItem("evo_lang", newLang);
              window.location.reload();
            }});
          }});
        }}
      }})();
    </script>

    <div id="root"></div>
  </body>
</html>
"""

with open("manager/dist/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("HTML injected with translations & language selector dropdown successfully!")
