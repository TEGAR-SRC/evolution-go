import json
import re

# Add new Dashboard translations to tools/create_translations.py dictionary
new_dashboard_translations = {
    "Total de Instâncias": {
        "pt": "Total de Instâncias",
        "en": "Total Instances",
        "id": "Total Instansi"
    },
    "Instâncias Conectadas": {
        "pt": "Instâncias Conectadas",
        "en": "Connected Instances",
        "id": "Instansi Tersambung"
    },
    "Instâncias Desconectadas": {
        "pt": "Instâncias Desconectadas",
        "en": "Disconnected Instances",
        "id": "Instansi Terputus"
    },
    "Minhas Instâncias": {
        "pt": "Minhas Instâncias",
        "en": "My Instances",
        "id": "Instansi Saya"
    },
    "Gerenciar": {
        "pt": "Gerenciar",
        "en": "Manage",
        "id": "Kelola"
    },
    "Ações": {
        "pt": "Ações",
        "en": "Actions",
        "id": "Tindakan"
    },
    "Visão geral em tempo real de suas instâncias WhatsApp": {
        "pt": "Visão geral em tempo real de suas instâncias WhatsApp",
        "en": "Real-time overview of your WhatsApp instances",
        "id": "Tinjauan waktu nyata instansi WhatsApp Anda"
    },
    "Aguarde...": {
        "pt": "Aguarde...",
        "en": "Please wait...",
        "id": "Harap tunggu..."
    }
}

# Load existing translations
with open("manager/translations.json", "r", encoding="utf-8") as f:
    translations = json.load(f)

# Update with new dashboard translations
translations.update(new_dashboard_translations)

# Save updated translations
with open("manager/translations.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)

print("Translations dictionary updated with Dashboard translations!")

# Re-run HTML injection to include the updated translation JSON
import subprocess
print("Re-injecting updated translations in HTML...")
with open("tools/inject_html.py", "r", encoding="utf-8") as f:
    inject_script = f.read()
exec(inject_script, globals())

# Now we will replace the placeholder function zz() in index-B7iM18f_.js with the rich Dashboard implementation
js_path = "manager/dist/assets/index-B7iM18f_.js"
with open(js_path, "r", encoding="utf-8") as f:
    js_content = f.read()

original_zz_pattern = 'function zz(){return m.jsxs("div",{className:"p-6",children:[m.jsx("h1",{className:"mb-4 text-2xl font-bold text-foreground",children:"Dashboard"}),m.jsx("p",{className:"text-muted-foreground",children:"Dashboard content will be implemented here..."})]})}'

# Verify that the original pattern is still exactly in the JS content
if original_zz_pattern not in js_content:
    print("Warning: Exact placeholder zz pattern not found. Trying flexible search...")
    # Attempt a more flexible regex search
    pattern = r'function\s+zz\s*\(\s*\)\s*\{\s*return\s+m\.jsxs\("div",\s*\{\s*className\s*:\s*"p-6"\s*,\s*children\s*:\s*\[\s*m\.jsx\("h1",\s*\{\s*className\s*:\s*"mb-4 text-2xl font-bold text-foreground"\s*,\s*children\s*:\s*"Dashboard"\s*\}\)\s*,\s*m\.jsx\("p",\s*\{\s*className\s*:\s*"text-muted-foreground"\s*,\s*children\s*:\s*"Dashboard content will be implemented here\.\.\."\s*\}\)\s*\]\s*\}\s*\)\s*\}'
    match = re.search(pattern, js_content)
    if match:
        original_zz_pattern = match.group(0)
        print("Flexible search succeeded. Found match.")
    else:
        raise Exception("Failed to locate placeholder zz component!")

rich_zz_implementation = """function zz() {
  const { instances, fetchInstances, isLoading } = _p();
  const navigate = Xr();

  b.useEffect(() => {
    fetchInstances();
  }, [fetchInstances]);

  const total = instances.length;
  const connected = instances.filter(i => i.connected || i.status === "open").length;
  const disconnected = total - connected;

  return m.jsxs("div", {
    className: "p-6 space-y-6",
    children: [
      m.jsxs("div", {
        children: [
          m.jsx("h1", {
            className: "text-2xl font-bold text-foreground",
            children: window.__tr("Dashboard")
          }),
          m.jsx("p", {
            className: "text-sm text-muted-foreground",
            children: window.__tr("Visão geral em tempo real de suas instâncias WhatsApp")
          })
        ]
      }),

      m.jsxs("div", {
        className: "grid grid-cols-1 md:grid-cols-3 gap-6",
        children: [
          m.jsxs("div", {
            className: "rounded-xl border border-border bg-card p-6 shadow-sm",
            children: [
              m.jsxs("div", {
                className: "flex items-center justify-between",
                children: [
                  m.jsx("span", {
                    className: "text-sm font-medium text-muted-foreground",
                    children: window.__tr("Total de Instâncias")
                  }),
                  m.jsx("span", {
                    className: "text-2xl",
                    children: "📱"
                  })
                ]
              }),
              m.jsx("div", {
                className: "mt-2 flex items-baseline gap-2",
                children: m.jsx("span", {
                  className: "text-3xl font-bold text-foreground",
                  children: total
                })
              })
            ]
          }),

          m.jsxs("div", {
            className: "rounded-xl border border-border bg-card p-6 shadow-sm",
            children: [
              m.jsxs("div", {
                className: "flex items-center justify-between",
                children: [
                  m.jsx("span", {
                    className: "text-sm font-medium text-muted-foreground",
                    children: window.__tr("Instâncias Conectadas")
                  }),
                  m.jsx("span", {
                    className: "flex h-2 w-2 rounded-full bg-emerald-500"
                  })
                ]
              }),
              m.jsx("div", {
                className: "mt-2 flex items-baseline gap-2",
                children: m.jsx("span", {
                  className: "text-3xl font-bold text-emerald-500",
                  children: connected
                })
              })
            ]
          }),

          m.jsxs("div", {
            className: "rounded-xl border border-border bg-card p-6 shadow-sm",
            children: [
              m.jsxs("div", {
                className: "flex items-center justify-between",
                children: [
                  m.jsx("span", {
                    className: "text-sm font-medium text-muted-foreground",
                    children: window.__tr("Instâncias Desconectadas")
                  }),
                  m.jsx("span", {
                    className: "flex h-2 w-2 rounded-full bg-amber-500"
                  })
                ]
              }),
              m.jsx("div", {
                className: "mt-2 flex items-baseline gap-2",
                children: m.jsx("span", {
                  className: "text-3xl font-bold text-amber-500",
                  children: disconnected
                })
              })
            ]
          })
        ]
      }),

      m.jsxs("div", {
        className: "rounded-xl border border-border bg-card shadow-sm overflow-hidden",
        children: [
          m.jsxs("div", {
            className: "border-b border-border bg-muted/40 px-6 py-4 flex items-center justify-between",
            children: [
              m.jsx("h2", {
                className: "text-lg font-semibold text-foreground",
                children: window.__tr("Minhas Instâncias")
              }),
              m.jsx("button", {
                onClick: () => navigate("/manager/instances"),
                className: "text-xs font-semibold text-primary hover:underline",
                children: window.__tr("Gerenciar")
              })
            ]
          }),

          isLoading
            ? m.jsx("div", {
                className: "p-12 text-center text-muted-foreground",
                children: window.__tr("Aguarde...")
              })
            : total === 0
            ? m.jsxs("div", {
                className: "p-12 text-center space-y-4",
                children: [
                  m.jsx("p", {
                    className: "text-sm text-muted-foreground",
                    children: window.__tr("Nenhuma instância encontrada")
                  }),
                  m.jsx("button", {
                    onClick: () => navigate("/manager/instances"),
                    className: "inline-flex items-center justify-center rounded-md bg-primary px-4 py-2 text-sm font-semibold text-primary-foreground shadow-sm hover:bg-primary/90 transition-colors",
                    children: window.__tr("Criar Instância")
                  })
                ]
              })
            : m.jsx("div", {
                className: "overflow-x-auto",
                children: m.jsxs("table", {
                  className: "w-full text-left text-sm",
                  children: [
                    m.jsx("thead", {
                      className: "bg-muted/30 text-xs font-semibold text-muted-foreground uppercase border-b border-border",
                      children: m.jsxs("tr", {
                        children: [
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Nome da Instância") }),
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Status") }),
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Proprietário") }),
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Ações") })
                        ]
                      })
                    }),
                    m.jsx("tbody", {
                      className: "divide-y divide-border",
                      children: instances.map(inst => {
                        const isConnected = inst.connected || inst.status === "open";
                        return m.jsxs("tr", {
                          className: "hover:bg-muted/10 transition-colors",
                          children: [
                            m.jsx("td", {
                              className: "px-6 py-4 font-medium text-foreground",
                              children: inst.instanceName
                            }),
                            m.jsx("td", {
                              className: "px-6 py-4",
                              children: m.jsx("span", {
                                className: `inline-flex items-center gap-1.5 rounded-full px-2 py-0.5 text-xs font-medium ${
                                  isConnected
                                    ? "bg-emerald-500/15 text-emerald-500"
                                    : "bg-amber-500/15 text-amber-500"
                                }`,
                                children: isConnected
                                  ? window.__tr("Conectado")
                                  : window.__tr("Desconectado")
                              })
                            }),
                            m.jsx("td", {
                              className: "px-6 py-4 text-muted-foreground font-mono text-xs",
                              children: inst.owner || "-"
                            }),
                            m.jsx("td", {
                              className: "px-6 py-4",
                              children: m.jsx("button", {
                                onClick: () => navigate(`/manager/instances/${inst.id}/settings`),
                                className: "inline-flex items-center gap-1 text-xs font-semibold text-primary hover:underline",
                                children: window.__tr("Configurações")
                              })
                            })
                          ]
                        }, inst.id);
                      })
                    })
                  ]
                })
              })
        ]
      })
    ]
  });
}"""

js_content = js_content.replace(original_zz_pattern, rich_zz_implementation)

with open(js_path, "w", encoding="utf-8") as f:
    f.write(js_content)

print("Rich Dashboard fully implemented and integrated successfully inside JS bundle!")
