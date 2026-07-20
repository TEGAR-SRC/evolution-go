import re
import json

# Define the dictionary of translations
translations = {
    "Marcar mensagens como lidas": {
        "pt": "Marcar mensagens como lidas",
        "en": "Mark messages as read",
        "id": "Tandai pesan sebagai dibaca"
    },
    "Ignorar mensagens de grupos": {
        "pt": "Ignorar mensagens de grupos",
        "en": "Ignore group messages",
        "id": "Abaikan pesan grup"
    },
    "Ignorar atualizações de status": {
        "pt": "Ignorar atualizações de status",
        "en": "Ignore status updates",
        "id": "Abaikan pembaruan status"
    },
    "Zona de Perigo": {
        "pt": "Zona de Perigo",
        "en": "Danger Zone",
        "id": "Zona Bahaya"
    },
    "Desconectar Instância": {
        "pt": "Desconectar Instância",
        "en": "Disconnect Instance",
        "id": "Putuskan Sambungan Instansi"
    },
    "Desconecta a instância do WhatsApp": {
        "pt": "Desconecta a instância do WhatsApp",
        "en": "Disconnects the WhatsApp instance",
        "id": "Memutuskan sambungan instansi WhatsApp"
    },
    "Desconectar": {
        "pt": "Desconectar",
        "en": "Disconnect",
        "id": "Putuskan Sambungan"
    },
    "Deletar Instância": {
        "pt": "Deletar Instância",
        "en": "Delete Instance",
        "id": "Hapus Instansi"
    },
    "Remove permanentemente esta instância": {
        "pt": "Remove permanentemente esta instância",
        "en": "Permanently remove this instance",
        "id": "Hapus instansi ini secara permanen"
    },
    "Deletar": {
        "pt": "Deletar",
        "en": "Delete",
        "id": "Hapus"
    },
    "Instância não encontrada": {
        "pt": "Instância não encontrada",
        "en": "Instance not found",
        "id": "Instansi tidak ditemukan"
    },
    "A instância ": {
        "pt": "A instância ",
        "en": "The instance ",
        "id": "Instansi "
    },
    " não foi encontrada.": {
        "pt": " não foi encontrada.",
        "en": " was not found.",
        "id": " tidak ditemukan."
    },
    "Voltar para Instâncias": {
        "pt": "Voltar para Instâncias",
        "en": "Back to Instances",
        "id": "Kembali ke Instansi"
    },
    "Mensagens": {
        "pt": "Mensagens",
        "en": "Messages",
        "id": "Pesan"
    },
    "Eventos": {
        "pt": "Eventos",
        "en": "Events",
        "id": "Acara"
    },
    "Configurações": {
        "pt": "Configurações",
        "en": "Settings",
        "id": "Pengaturan"
    },
    "Ativando licenca...": {
        "pt": "Ativando licenca...",
        "en": "Activating license...",
        "id": "Mengaktifkan lisensi..."
    },
    "Aguarde enquanto ativamos sua licenca.": {
        "pt": "Aguarde enquanto ativamos sua licenca.",
        "en": "Please wait while we activate your license.",
        "id": "Harap tunggu sementara kami mengaktifkan lisensi Anda."
    },
    "Licenca ativada!": {
        "pt": "Licenca ativada!",
        "en": "License activated!",
        "id": "Lisensi diaktifkan!"
    },
    "Redirecionando para o login...": {
        "pt": "Redirecionando para o login...",
        "en": "Redirecting to login...",
        "id": "Mengalihkan ke halaman masuk..."
    },
    "Erro na ativacao": {
        "pt": "Erro na ativacao",
        "en": "Activation error",
        "id": "Kesalahan aktivasi"
    },
    "Voltar ao login": {
        "pt": "Voltar ao login",
        "en": "Back to login",
        "id": "Kembali ke halaman masuk"
    },
    "Tentar novamente": {
        "pt": "Tentar novamente",
        "en": "Try again",
        "id": "Coba lagi"
    },
    "Como conectar:": {
        "pt": "Como conectar:",
        "en": "How to connect:",
        "id": "Cara menyambungkan:"
    },
    "1. Instale a extensão": {
        "pt": "1. Instale a extensão",
        "en": "1. Install the extension",
        "id": "1. Pasang ekstensi"
    },
    " no Chrome/Edge (só na primeira vez).": {
        "pt": " no Chrome/Edge (só na primeira vez).",
        "en": " in Chrome/Edge (first time only).",
        "id": " di Chrome/Edge (pertama kali saja)."
    },
    "2. Toque em Menu ou Configurações": {
        "pt": "2. Toque em Menu ou Configurações",
        "en": "2. Tap Menu or Settings",
        "id": "2. Ketuk Menu atau Pengaturan"
    },
    "4. Volte aqui e aguarde a conexão concluir.": {
        "pt": "4. Volte aqui e aguarde a conexão concluir.",
        "en": "4. Come back here and wait for the connection to complete.",
        "id": "4. Kembali ke sini dan tunggu sambungan selesai."
    },
    "5. Aponte seu celular para esta tela para capturar o código": {
        "pt": "5. Aponte seu celular para esta tela para capturar o código",
        "en": "5. Point your phone at this screen to capture the code",
        "id": "5. Arahkan ponsel Anda ke layar ini untuk mengambil kode"
    },
    "Criar Instância": {
        "pt": "Criar Instância",
        "en": "Create Instance",
        "id": "Buat Instansi"
    },
    "Nova Instância": {
        "pt": "Nova Instância",
        "en": "New Instance",
        "id": "Instansi Baru"
    },
    "Crie sua primeira instância para começar a usar o Evolution GO": {
        "pt": "Crie sua primeira instância para começar a usar o Evolution GO",
        "en": "Create your first instance to start using Evolution GO",
        "id": "Buat instansi pertama Anda untuk mulai menggunakan Evolution GO"
    },
    "Crie uma nova instância WhatsApp para gerenciar suas conversas": {
        "pt": "Crie uma nova instância WhatsApp para gerenciar suas conversas",
        "en": "Create a new WhatsApp instance to manage your conversations",
        "id": "Buat instansi WhatsApp baru untuk mengelola percakapan Anda"
    },
    "Nome da Instância": {
        "pt": "Nome da Instância",
        "en": "Instance Name",
        "id": "Nama Instansi"
    },
    "Nome da Instância ": {
        "pt": "Nome da Instância ",
        "en": "Instance Name ",
        "id": "Nama Instansi "
    },
    "Se não informado, será gerado um UUID automaticamente": {
        "pt": "Se não informado, será gerado um UUID automaticamente",
        "en": "If not provided, a UUID will be generated automatically",
        "id": "Jika tidak diisi, UUID akan dibuat secara otomatis"
    },
    "Número": {
        "pt": "Número",
        "en": "Number",
        "id": "Nomor"
    },
    "Número (com DDI)": {
        "pt": "Número (com DDI)",
        "en": "Number (with country code)",
        "id": "Nomor (dengan kode negara)"
    },
    "Se fornecido, será gerado um código de pareamento (pairing code)": {
        "pt": "Se fornecido, será gerado um código de pareamento (pairing code)",
        "en": "If provided, a pairing code will be generated",
        "id": "Jika disediakan, kode penyandingan akan dibuat"
    },
    "Configuração de Proxy (Opcional)": {
        "pt": "Configuração de Proxy (Opcional)",
        "en": "Proxy Configuration (Optional)",
        "id": "Konfigurasi Proksi (Opsional)"
    },
    "Usuário (Opcional)": {
        "pt": "Usuário (Opcional)",
        "en": "Username (Optional)",
        "id": "Nama Pengguna (Opsional)"
    },
    "Usuário do proxy": {
        "pt": "Usuário do proxy",
        "en": "Proxy username",
        "id": "Nama pengguna proksi"
    },
    "Senha (Opcional)": {
        "pt": "Senha (Opcional)",
        "en": "Password (Optional)",
        "id": "Kata Sandi (Opsional)"
    },
    "Senha do proxy": {
        "pt": "Senha do proxy",
        "en": "Proxy password",
        "id": "Kata sandi proksi"
    },
    "Conectar": {
        "pt": "Conectar",
        "en": "Connect",
        "id": "Sambungkan"
    },
    "Entrar": {
        "pt": "Entrar",
        "en": "Sign In",
        "id": "Masuk"
    },
    "Entrar na sua conta": {
        "pt": "Entrar na sua conta",
        "en": "Sign in to your account",
        "id": "Masuk ke akun Anda"
    },
    "Token da Instância": {
        "pt": "Token da Instância",
        "en": "Instance Token",
        "id": "Token Instansi"
    },
    "Token da instância não encontrado": {
        "pt": "Token da instância não encontrado",
        "en": "Instance token not found",
        "id": "Token instansi tidak ditemukan"
    },
    "URL da API é obrigatória": {
        "pt": "URL da API é obrigatória",
        "en": "API URL is required",
        "id": "URL API wajib diisi"
    },
    "API Key é obrigatória": {
        "pt": "API Key é obrigatória",
        "en": "API Key is required",
        "id": "API Key wajib diisi"
    },
    "Buscar instâncias...": {
        "pt": "Buscar instâncias...",
        "en": "Search instances...",
        "id": "Cari instansi..."
    },
    "Conectar WhatsApp": {
        "pt": "Conectar WhatsApp",
        "en": "Connect WhatsApp",
        "id": "Sambungkan WhatsApp"
    },
    "Configurar Conexão - ": {
        "pt": "Configurar Conexão - ",
        "en": "Configure Connection - ",
        "id": "Konfigurasi Sambungan - "
    },
    "Webhook URL (opcional)": {
        "pt": "Webhook URL (opcional)",
        "en": "Webhook URL (optional)",
        "id": "URL Webhook (opsional)"
    },
    "URL que receberá os eventos do WhatsApp": {
        "pt": "URL que receberá os eventos do WhatsApp",
        "en": "URL that will receive WhatsApp events",
        "id": "URL yang akan menerima acara WhatsApp"
    },
    "Eventos para Webhook": {
        "pt": "Eventos para Webhook",
        "en": "Webhook Events",
        "id": "Acara untuk Webhook"
    },
    "Seleciona todos os eventos (recomendado)": {
        "pt": "Seleciona todos os eventos (recomendado)",
        "en": "Select all events (recommended)",
        "id": "Pilih semua acara (direkomendasikan)"
    },
    "Produtores de Eventos": {
        "pt": "Produtores de Eventos",
        "en": "Event Producers",
        "id": "Produsen Acara"
    },
    "Salvar Webhook": {
        "pt": "Salvar Webhook",
        "en": "Save Webhook",
        "id": "Simpan Webhook"
    },
    "Salvar Avançadas": {
        "pt": "Salvar Avançadas",
        "en": "Save Advanced",
        "id": "Simpan Pengaturan Lanjutan"
    },
    "Remover Instância": {
        "pt": "Remover Instância",
        "en": "Remove Instance",
        "id": "Hapus Instansi"
    },
    "Você está prestes a remover a instância ": {
        "pt": "Você está prestes a remover a instância ",
        "en": "You are about to remove the instance ",
        "id": "Anda akan menghapus instansi "
    },
    "Esta ação não pode ser desfeita.": {
        "pt": "Esta ação não pode ser desfeita.",
        "en": "This action cannot be undone.",
        "id": "Tindakan ini tidak dapat dibatalkan."
    },
    "Digite o nome da instância para confirmar:": {
        "pt": "Digite o nome da instância para confirmar:",
        "en": "Type the instance name to confirm:",
        "id": "Ketik nama instansi untuk mengonfirmasi:"
    },
    "Confirmar": {
        "pt": "Confirmar",
        "en": "Confirm",
        "id": "Konfirmasi"
    },
    "Cancelar": {
        "pt": "Cancelar",
        "en": "Cancel",
        "id": "Batal"
    },
    "Salvando...": {
        "pt": "Salvando...",
        "en": "Saving...",
        "id": "Menyimpan..."
    },
    "Executar": {
        "pt": "Executar",
        "en": "Execute",
        "id": "Jalankan"
    },
    "Executando...": {
        "pt": "Executando...",
        "en": "Executing...",
        "id": "Menjalankan..."
    },
    "Resposta": {
        "pt": "Resposta",
        "en": "Response",
        "id": "Respons"
    },
    "Selecione um endpoint a esquerda.": {
        "pt": "Selecione um endpoint a esquerda.",
        "en": "Select an endpoint on the left.",
        "id": "Pilih titik akhir di sebelah kiri."
    },
    "Nao foi possivel carregar /swagger/doc.json. Verifique se o servidor esta online.": {
        "pt": "Nao foi possivel carregar /swagger/doc.json. Verifique se o servidor esta online.",
        "en": "Could not load /swagger/doc.json. Check if the server is online.",
        "id": "Tidak dapat memuat /swagger/doc.json. Periksa apakah server sedang online."
    },
    "Autenticacao (header apikey)": {
        "pt": "Autenticacao (header apikey)",
        "en": "Authentication (apikey header)",
        "id": "Autentikasi (header apikey)"
    },
    "Instancia": {
        "pt": "Instancia",
        "en": "Instance",
        "id": "Instansi"
    },
    "Custom": {
        "pt": "Custom",
        "en": "Custom",
        "id": "Kustom"
    },
    "Path parameters": {
        "pt": "Path parameters",
        "en": "Path parameters",
        "id": "Parameter path"
    },
    "Query parameters": {
        "pt": "Query parameters",
        "en": "Query parameters",
        "id": "Parameter query"
    },
    "Headers extras (JSON ou Key: value por linha)": {
        "pt": "Headers extras (JSON ou Key: value por linha)",
        "en": "Extra headers (JSON or Key: value per line)",
        "id": "Header tambahan (JSON atau Key: value per baris)"
    },
    "Descricao": {
        "pt": "Descricao",
        "en": "Description",
        "id": "Deskripsi"
    },
    "Código de Pareamento": {
        "pt": "Código de Pareamento",
        "en": "Pairing Code",
        "id": "Kode Penyandingan"
    },
    "Aguarde enquanto geramos o código...": {
        "pt": "Aguarde enquanto geramos o código...",
        "en": "Please wait while we generate the code...",
        "id": "Harap tunggu selagi kami membuat kode..."
    },
    "Código gerado com sucesso!": {
        "pt": "Código gerado com sucesso!",
        "en": "Code generated successfully!",
        "id": "Kode berhasil dibuat!"
    },
    "Copiar Código": {
        "pt": "Copiar Código",
        "en": "Copy Code",
        "id": "Salin Kode"
    },
    "Código copiado!": {
        "pt": "Código copiado!",
        "en": "Code copied!",
        "id": "Kode disalin!"
    },
    "Código de confirmação": {
        "pt": "Código de confirmação",
        "en": "Confirmation code",
        "id": "Kode konfirmasi"
    },
    "Confirme na aba do WhatsApp Web se o código coincide.": {
        "pt": "Confirme na aba do WhatsApp Web se o código coincide.",
        "en": "Confirm in the WhatsApp Web tab if the code matches.",
        "id": "Konfirmasikan di tab WhatsApp Web jika kode cocok."
    },
    "QR Code ainda não disponível, aguarde alguns segundos...": {
        "pt": "QR Code ainda não disponível, aguarde alguns segundos...",
        "en": "QR Code not available yet, please wait a few seconds...",
        "id": "QR Code belum tersedia, harap tunggu beberapa detik..."
    },
    "Escaneie o QR Code abaixo com seu WhatsApp para conectar a instância": {
        "pt": "Escaneie o QR Code abaixo com seu WhatsApp para conectar a instância",
        "en": "Scan the QR Code below with your WhatsApp to connect the instance",
        "id": "Pindai QR Code di bawah dengan WhatsApp Anda untuk menyambungkan instansi"
    },
    "Status": {
        "pt": "Status",
        "en": "Status",
        "id": "Status"
    },
    "Conectado": {
        "pt": "Conectado",
        "en": "Connected",
        "id": "Tersambung"
    },
    "Desconectado": {
        "pt": "Desconectado",
        "en": "Disconnected",
        "id": "Terputus"
    },
    "Proprietário": {
        "pt": "Proprietário",
        "en": "Owner",
        "id": "Pemilik"
    },
    "A API Key é o valor da variável": {
        "pt": "A API Key é o valor da variável",
        "en": "The API Key is the value of the variable",
        "id": "API Key adalah nilai dari variabel"
    },
    "Instância criada com sucesso!": {
        "pt": "Instância criada com sucesso!",
        "en": "Instance created successfully!",
        "id": "Instansi berhasil dibuat!"
    },
    "Erro ao criar instância. Tente novamente.": {
        "pt": "Erro ao criar instância. Tente novamente.",
        "en": "Error creating instance. Please try again.",
        "id": "Kesalahan saat membuat instansi. Silakan coba lagi."
    },
    "Erro ao conectar instância": {
        "pt": "Erro ao conectar instância",
        "en": "Error connecting instance",
        "id": "Kesalahan menyambungkan instansi"
    },
    "Erro ao desconectar instância": {
        "pt": "Erro ao desconectar instância",
        "en": "Error disconnecting instance",
        "id": "Kesalahan memutuskan sambungan instansi"
    },
    "Erro ao deletar instância": {
        "pt": "Erro ao deletar instância",
        "en": "Error deleting instance",
        "id": "Kesalahan menghapus instansi"
    },
    "Erro ao atualizar configurações": {
        "pt": "Erro ao atualizar configurações",
        "en": "Error updating settings",
        "id": "Kesalahan memperbarui pengaturan"
    },
    "Erro ao atualizar webhook": {
        "pt": "Erro ao atualizar webhook",
        "en": "Error updating webhook",
        "id": "Kesalahan memperbarui webhook"
    },
    "Nenhuma instância encontrada": {
        "pt": "Nenhuma instância encontrada",
        "en": "No instances found",
        "id": "Tidak ada instansi ditemukan"
    },
    "Entrar na comunidade": {
        "pt": "Entrar na comunidade",
        "en": "Join the community",
        "id": "Bergabung dengan komunitas"
    },
    "Evolution GO Manager": {
        "pt": "Evolution GO Manager",
        "en": "Evolution GO Manager",
        "id": "Evolution GO Manager"
    },
    "Gerencie suas instâncias WhatsApp do Evolution GO": {
        "pt": "Gerencie suas instâncias WhatsApp do Evolution GO",
        "en": "Manage your Evolution GO WhatsApp instances",
        "id": "Kelola instansi WhatsApp Evolution GO Anda"
    },
    "Interface moderna para gerenciamento de instâncias WhatsApp": {
        "pt": "Interface moderna para gerenciamento de instâncias WhatsApp",
        "en": "Modern interface for WhatsApp instance management",
        "id": "Antarmuka modern untuk manajemen instansi WhatsApp"
    },
    "Gerencie múltiplas instâncias WhatsApp com alta performance": {
        "pt": "Gerencie múltiplas instâncias WhatsApp com alta performance",
        "en": "Manage multiple WhatsApp instances with high performance",
        "id": "Kelola beberapa instansi WhatsApp dengan performa tinggi"
    },
    "Integração via API REST com Evolution GO": {
        "pt": "Integração via API REST com Evolution GO",
        "en": "REST API integration with Evolution GO",
        "id": "Integrasi REST API dengan Evolution GO"
    },
    "Autenticação robusta e controle total sobre suas instâncias": {
        "pt": "Autenticação robusta e controle total sobre suas instâncias",
        "en": "Robust authentication and total control over your instances",
        "id": "Autentikasi kokoh dan kendali penuh atas instansi Anda"
    },
    "Rápido e Eficiente": {
        "pt": "Rápido e Eficiente",
        "en": "Fast and Efficient",
        "id": "Cepat dan Efisien"
    },
    "Sair": {
        "pt": "Sair",
        "en": "Logout",
        "id": "Keluar"
    },
    "A API Key é o valor da variável": {
        "pt": "A API Key é o valor da variável",
        "en": "The API Key is the value of the variable",
        "id": "API Key adalah nilai dari variabel"
    },
    "para concluir a conexão da instância ": {
        "pt": "para concluir a conexão da instância ",
        "en": "to complete the instance connection ",
        "id": "untuk menyelesaikan sambungan instansi "
    },
    "O botão abaixo não funcionará até o servidor ser configurado com uma URL acessível pelo navegador.": {
        "pt": "O botão abaixo não funcionará até o servidor ser configurado com uma URL acessível pelo navegador.",
        "en": "The button below will not work until the server is configured with a URL accessible by the browser.",
        "id": "Tombol di bawah ini tidak akan berfungsi hingga server dikonfigurasi dengan URL yang dapat diakses oleh browser."
    },
    "Esta ação não pode ser desfeita.": {
        "pt": "Esta ação não pode ser desfeita.",
        "en": "This action cannot be undone.",
        "id": "Tindakan ini tidak dapat dibatalkan."
    },
    "A URL pública da API não está configurada (": {
        "pt": "A URL pública da API não está configurada (",
        "en": "The public API URL is not configured (",
        "id": "URL API publik tidak dikonfigurasi ("
    },
    "Erro de conexão. Verifique sua internet e tente novamente.": {
        "pt": "Erro de conexão. Verifique sua internet e tente novamente.",
        "en": "Connection error. Please check your internet and try again.",
        "id": "Kesalahan sambungan. Silakan periksa internet Anda dan coba lagi."
    },
    "Licenca ativada com sucesso!": {
        "pt": "Licenca ativada com sucesso!",
        "en": "License activated successfully!",
        "id": "Lisensi berhasil diaktifkan!"
    },
    "Aguarde enquanto ativamos sua licenca.": {
        "pt": "Aguarde enquanto ativamos sua licenca.",
        "en": "Please wait while we activate your license.",
        "id": "Harap tunggu sementara kami mengaktifkan lisensi Anda."
    },
    "Codigo de autorizacao nao encontrado na URL.": {
        "pt": "Codigo de autorizacao nao encontrado na URL.",
        "en": "Authorization code not found in the URL.",
        "id": "Kode otorisasi tidak ditemukan di URL."
    },
    "Falha ao ativar licenca.": {
        "pt": "Falha ao ativar licenca.",
        "en": "Failed to activate license.",
        "id": "Gagal mengaktifkan lisensi."
    },
    "Erro ao ativar licenca.": {
        "pt": "Erro ao ativar licenca.",
        "en": "Error activating license.",
        "id": "Kesalahan mengaktifkan lisensi."
    },
    "Erro ao fazer login:": {
        "pt": "Erro ao fazer login:",
        "en": "Error signing in:",
        "id": "Kesalahan saat masuk:"
    },
    "Erro ao buscar instâncias": {
        "pt": "Erro ao buscar instâncias",
        "en": "Error fetching instances",
        "id": "Kesalahan mengambil instansi"
    },
    "Conectado com Sucesso!": {
        "pt": "Conectado com Sucesso!",
        "en": "Successfully Connected!",
        "id": "Berhasil Tersambung!"
    },
    "Conectado com sucesso!": {
        "pt": "Conectado com sucesso!",
        "en": "Successfully connected!",
        "id": "Berhasil tersambung!"
    },
    "Erro ao conectar. Verifique a URL e API Key.": {
        "pt": "Erro ao conectar. Verifique a URL e API Key.",
        "en": "Error connecting. Please verify the URL and API Key.",
        "id": "Kesalahan sambungan. Silakan verifikasi URL dan API Key."
    },
    "Erro de rede desconhecido": {
        "pt": "Erro de rede desconhecido",
        "en": "Unknown network error",
        "id": "Kesalahan jaringan tidak dikenal"
    },
    "Erro desconhecido ao enviar.": {
        "pt": "Erro desconhecido ao enviar.",
        "en": "Unknown error while sending.",
        "id": "Kesalahan tidak dikenal saat mengirim."
    },
    "Erro ao carregar dados da instância": {
        "pt": "Erro ao carregar dados da instância",
        "en": "Error loading instance data",
        "id": "Kesalahan memuat data instansi"
    },
    "Configurações avançadas atualizadas!": {
        "pt": "Configurações avançadas atualizadas!",
        "en": "Advanced settings updated!",
        "id": "Pengaturan lanjutan berhasil diperbarui!"
    },
    "Configurações de webhook atualizadas!": {
        "pt": "Configurações de webhook atualizadas!",
        "en": "Webhook settings updated!",
        "id": "Pengaturan webhook berhasil diperbarui!"
    },
    "Erro ao atualizar QR Code": {
        "pt": "Erro ao atualizar QR Code",
        "en": "Error updating QR Code",
        "id": "Kesalahan memperbarui QR Code"
    },
    "Erro ao atualizar QR Code:": {
        "pt": "Erro ao atualizar QR Code:",
        "en": "Error updating QR Code:",
        "id": "Kesalahan memperbarui QR Code:"
    },
    "Erro ao buscar QR Code:": {
        "pt": "Erro ao buscar QR Code:",
        "en": "Error fetching QR Code:",
        "id": "Kesalahan mengambil QR Code:"
    },
    "Erro ao atualizar webhook:": {
        "pt": "Erro ao atualizar webhook:",
        "en": "Error updating webhook:",
        "id": "Kesalahan memperbarui webhook:"
    },
    "Erro ao atualizar configurações:": {
        "pt": "Erro ao atualizar configurações:",
        "en": "Error updating settings:",
        "id": "Kesalahan memperbarui pengaturan:"
    },
    "Erro ao deletar instância:": {
        "pt": "Erro ao deletar instância:",
        "en": "Error deleting instance:",
        "id": "Kesalahan menghapus instansi:"
    },
    "Erro ao desconectar instância:": {
        "pt": "Erro ao desconectar instância:",
        "en": "Error disconnecting instance:",
        "id": "Kesalahan memutuskan sambungan instansi:"
    },
    "Erro ao conectar instância:": {
        "pt": "Erro ao conectar instância:",
        "en": "Error connecting instance:",
        "id": "Kesalahan menyambungkan instansi:"
    },
    "Erro ao remover instância:": {
        "pt": "Erro ao remover instância:",
        "en": "Error removing instance:",
        "id": "Kesalahan menghapus instansi:"
    },
    "Erro ao buscar instância:": {
        "pt": "Erro ao buscar instância:",
        "en": "Error fetching instance:",
        "id": "Kesalahan mengambil instansi:"
    },
    "Erro ao remover instância": {
        "pt": "Erro ao remover instância",
        "en": "Error removing instance",
        "id": "Kesalahan menghapus instansi"
    },
    "Erro ao enviar mensagem": {
        "pt": "Erro ao enviar mensagem",
        "en": "Error sending message",
        "id": "Kesalahan mengirim pesan"
    },
    "Erro ao criar instância:": {
        "pt": "Erro ao criar instância:",
        "en": "Error creating instance:",
        "id": "Kesalahan membuat instansi:"
    },
    "Erro": {
        "pt": "Erro",
        "en": "Error",
        "id": "Kesalahan"
    },
    "Sucesso": {
        "pt": "Sucesso",
        "en": "Success",
        "id": "Sukses"
    },
    "Enviado com sucesso": {
        "pt": "Enviado com sucesso",
        "en": "Sent successfully",
        "id": "Berhasil dikirim"
    },
    "Teste enviado com sucesso!": {
        "pt": "Teste enviado com sucesso!",
        "en": "Test sent successfully!",
        "id": "Tes berhasil dikirim!"
    },
    "Mensagem enviada com sucesso!": {
        "pt": "Mensagem enviada com sucesso!",
        "en": "Message sent successfully!",
        "id": "Pesan berhasil dikirim!"
    },
    "Nome da instância é obrigatório": {
        "pt": "Nome da instância é obrigatório",
        "en": "Instance name is required",
        "id": "Nama instansi wajib diisi"
    },
    "Nome deve conter apenas letras, números, hífen e underscore": {
        "pt": "Nome deve conter apenas letras, números, hífen e underscore",
        "en": "Name must contain only letters, numbers, hyphen, and underscore",
        "id": "Nama hanya boleh mengandung huruf, angka, tanda hubung, dan garis bawah"
    },
    "Nome deve ter no máximo 50 caracteres": {
        "pt": "Nome deve ter no máximo 50 caracteres",
        "en": "Name must be 50 characters maximum",
        "id": "Nama maksimal harus 50 karakter"
    },
    "Número é obrigatório": {
        "pt": "Número é obrigatório",
        "en": "Number is required",
        "id": "Nomor wajib diisi"
    },
    "Mensagem é obrigatória": {
        "pt": "Mensagem é obrigatória",
        "en": "Message is required",
        "id": "Pesan wajib diisi"
    },
    "Use apenas letras, números, hífen (-) e underscore (_)": {
        "pt": "Use apenas letras, números, hífen (-) e underscore (_)",
        "en": "Use only letters, numbers, hyphen (-), and underscore (_)",
        "id": "Gunakan hanya huruf, angka, tanda hubung (-), dan garis bawah (_)"
    },
    "Informações da Instância": {
        "pt": "Informações da Instância",
        "en": "Instance Information",
        "id": "Informasi Instansi"
    },
    "Testar mensagens - ": {
        "pt": "Testar mensagens - ",
        "en": "Test messages - ",
        "id": "Uji pesan - "
    },
    "Eventos Individuais:": {
        "pt": "Eventos Individuais:",
        "en": "Individual Events:",
        "id": "Acara Individu:"
    },
    "Eventos para Webhook (": {
        "pt": "Eventos para Webhook (",
        "en": "Webhook Events (",
        "id": "Acara untuk Webhook ("
    },
    "Precisa da extensão?": {
        "pt": "Precisa da extensão?",
        "en": "Need the extension?",
        "id": "Butuh ekstensi?"
    },
    "Padrão": {
        "pt": "Padrão",
        "en": "Default",
        "id": "Bawaan"
    }
}

# Write out the translations to a json file to be injected
with open("manager/translations.json", "w", encoding="utf-8") as f:
    json.dump(translations, f, ensure_ascii=False, indent=2)
print("Translations dictionary created with", len(translations), "keys")
