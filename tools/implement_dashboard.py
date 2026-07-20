import json
import re

# Add new Dashboard translations to dictionary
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
    },
    "Integrações": {
        "pt": "Integrações",
        "en": "Integrations",
        "id": "Integrasi"
    },
    "Integrações Ativas": {
        "pt": "Integrações Ativas",
        "en": "Active Integrations",
        "id": "Integrasi Aktif"
    },
    "Configurações Avançadas": {
        "pt": "Configurações Avançadas",
        "en": "Advanced Settings",
        "id": "Pengaturan Lanjutan"
    },
    "Online": {
        "pt": "Online",
        "en": "Online",
        "id": "Online"
    },
    "Reject": {
        "pt": "Reject",
        "en": "Reject",
        "id": "Tolak"
    },
    "Read": {
        "pt": "Read",
        "en": "Read",
        "id": "Dibaca"
    },
    "Ignore": {
        "pt": "Ignore",
        "en": "Ignore",
        "id": "Abaikan"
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

print("Translations dictionary updated with rich Dashboard translations!")

# Re-run HTML injection to include the updated translation JSON
with open("tools/inject_html.py", "r", encoding="utf-8") as f:
    inject_script = f.read()
exec(inject_script, globals())

# Now we will replace function zz() in index-B7iM18f_.js with the rich Dashboard implementation
js_path = "manager/dist/assets/index-B7iM18f_.js"
with open(js_path, "r", encoding="utf-8") as f:
    js_content = f.read()

# Locate where function zz() is currently defined
# We can search for the original placeholder or our previous implementation of zz().
# To be robust, let's search for the start: 'function zz(){' or 'function zz() {'
idx = js_content.find("function zz()")
if idx == -1:
    idx = js_content.find("function zz(){")

if idx == -1:
    raise Exception("Failed to locate zz component in JS bundle!")

# Find the end of the function by counting brackets {}
bracket_count = 0
start_idx = js_content.find("{", idx)
end_idx = -1
for i in range(start_idx, len(js_content)):
    if js_content[i] == "{":
        bracket_count += 1
    elif js_content[i] == "}":
        bracket_count -= 1
        if bracket_count == 0:
            end_idx = i + 1
            break

if end_idx == -1:
    raise Exception("Failed to parse brackets for zz function!")

original_zz_code = js_content[idx:end_idx]
print(f"Located current zz function to replace (length {len(original_zz_code)})")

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
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Integrações") }),
                          m.jsx("th", { className: "px-6 py-3", children: window.__tr("Configurações Avançadas") }),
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
                              children: m.jsxs("div", {
                                className: "flex gap-2 flex-wrap",
                                children: [
                                  inst.webhook && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-blue-500/10 text-blue-500 px-1.5 py-0.5 text-[10px] font-semibold border border-blue-500/20",
                                    children: "Webhook"
                                  }),
                                  inst.websocketEnable && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-purple-500/10 text-purple-500 px-1.5 py-0.5 text-[10px] font-semibold border border-purple-500/20",
                                    children: "WebSocket"
                                  }),
                                  inst.rabbitmqEnable && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-orange-500/10 text-orange-500 px-1.5 py-0.5 text-[10px] font-semibold border border-orange-500/20",
                                    children: "RabbitMQ"
                                  }),
                                  inst.natsEnable && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-teal-500/10 text-teal-500 px-1.5 py-0.5 text-[10px] font-semibold border border-teal-500/20",
                                    children: "NATS"
                                  }),
                                  (!inst.webhook && !inst.websocketEnable && !inst.rabbitmqEnable && !inst.natsEnable) && m.jsx("span", {
                                    className: "text-muted-foreground text-xs",
                                    children: "-"
                                  })
                                ]
                              })
                            }),
                            m.jsx("td", {
                              className: "px-6 py-4",
                              children: m.jsxs("div", {
                                className: "flex gap-2 flex-wrap",
                                children: [
                                  inst.alwaysOnline && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-green-500/15 text-green-500 px-1.5 py-0.5 text-[10px] font-semibold",
                                    children: window.__tr("Online")
                                  }),
                                  inst.rejectCall && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-red-500/15 text-red-500 px-1.5 py-0.5 text-[10px] font-semibold",
                                    children: window.__tr("Reject")
                                  }),
                                  inst.readMessages && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-blue-500/15 text-blue-500 px-1.5 py-0.5 text-[10px] font-semibold",
                                    children: window.__tr("Read")
                                  }),
                                  inst.ignoreGroups && m.jsx("span", {
                                    className: "inline-flex items-center rounded bg-gray-500/15 text-gray-500 px-1.5 py-0.5 text-[10px] font-semibold",
                                    children: window.__tr("Ignore")
                                  }),
                                  (!inst.alwaysOnline && !inst.rejectCall && !inst.readMessages && !inst.ignoreGroups) && m.jsx("span", {
                                    className: "text-muted-foreground text-xs",
                                    children: "-"
                                  })
                                ]
                              })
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

js_content = js_content.replace(original_zz_code, rich_zz_implementation)

with open(js_path, "w", encoding="utf-8") as f:
    f.write(js_content)

print("Rich Dashboard fully updated with more real-time API integrations and advanced settings columns!")
