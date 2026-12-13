#define UNICODE
#define _UNICODE
#include <windows.h>
#include <winhttp.h>
#include <process.h>
#include <commdlg.h>
#include <shellapi.h>
#include <strsafe.h>
#include <wchar.h>
#include <stdio.h>
#include <string.h>

static const wchar_t *runKey=L"Software\\Microsoft\\Windows\\CurrentVersion\\Run";
static const wchar_t *runName=L"TetherlumeDesktop";
static const wchar_t *settings = L"Software\\Molitor\\AndroidDesk";
static HANDLE session;
static BOOL mirrorArranged;
static BOOL mirrorRecord;
static BOOL mirrorControls=TRUE;
static BOOL mirrorClosing;
static ULONGLONG mirrorCloseStarted;
static BOOL mirrorCloseNotice;
static BOOL mirrorReadyAnnounced;
static BOOL mirror_window_valid(void);
static BOOL desktopDocked;
static int mirrorMode=1;
static int videoProfile=1;
static BOOL forwardAudio=FALSE;
static wchar_t sessionEndpoint[32];
static BOOL nativeWifiSession;
static const wchar_t *video_options(int profile){
    switch(profile){
    case 0: return L" --max-size=1024 --max-fps=60 --video-bit-rate=4M";
    case 2: return L" --max-fps=60 --video-bit-rate=20M";
    case 3: return L" --max-size=800 --max-fps=30 --video-bit-rate=2M";
    default: return L" --max-fps=60 --video-bit-rate=12M";
    }
}
static HWND mirrorWindow;
static BOOL mirror_window_valid(void){
    DWORD pid=0;
    if(!session || !mirrorWindow || !IsWindow(mirrorWindow))return FALSE;
    GetWindowThreadProcessId(mirrorWindow,&pid);
    return pid!=0 && pid==GetProcessId(session);
}
static BOOL CALLBACK find_mirror(HWND hwnd, LPARAM arg) {
    DWORD pid=0; GetWindowThreadProcessId(hwnd,&pid);
    if(pid!=(DWORD)arg || !IsWindowVisible(hwnd) || GetWindow(hwnd,GW_OWNER)) return TRUE;
    wchar_t title[128]; GetWindowTextW(hwnd,title,128);
    if(wcscmp(title,L"Tetherlume")!=0) return TRUE;
    mirrorWindow=hwnd; return FALSE;
}
static void arrange_mirror(HWND launcher) {
    if(!session || mirrorArranged) return;
    mirrorWindow=NULL; EnumWindows(find_mirror,(LPARAM)GetProcessId(session));
    if(!mirrorWindow) return;
    HICON icon=LoadIconW(GetModuleHandleW(NULL),MAKEINTRESOURCEW(1));
    if(icon){DWORD_PTR ignored; SendMessageTimeoutW(mirrorWindow,WM_SETICON,ICON_BIG,(LPARAM)icon,SMTO_ABORTIFHUNG,500,&ignored); SendMessageTimeoutW(mirrorWindow,WM_SETICON,ICON_SMALL,(LPARAM)icon,SMTO_ABORTIFHUNG,500,&ignored);}
    /* Large and compact portrait modes fit the real device aspect ratio to the monitor.
       Do not overlay the launcher with a second top-level window. */
    if(mirrorMode!=1 && mirrorMode!=4){mirrorArranged=TRUE;if(mirrorMode==2 || !mirrorControls) ShowWindow(launcher,SW_MINIMIZE);return;}
    if(IsZoomed(mirrorWindow)) ShowWindow(mirrorWindow,SW_RESTORE);
    RECT client,frame; GetClientRect(mirrorWindow,&client); GetWindowRect(mirrorWindow,&frame);
    int cw=client.right, ch=client.bottom;
    if(cw<1 || ch<1) return;
    MONITORINFO mi={sizeof(mi)};
    if(!GetMonitorInfoW(MonitorFromWindow(launcher,MONITOR_DEFAULTTONEAREST),&mi)) return;
    RECT a=mi.rcWork; int aw=a.right-a.left, ah=a.bottom-a.top;
    int width=frame.right-frame.left,height=frame.bottom-frame.top;
    if(width<1||height<1)return;
    /* Keep oversized windows reachable on small screens and secondary monitors.
       Preserve the decoder's dimensions rather than stretching the video. */
    if(aw<=0 || ah<=0)return;
    int x=a.left+(width<aw?(aw-width)/2:0);
    int y=a.top+(height<ah?(ah-height)/2:0);
    if(!SetWindowPos(mirrorWindow,NULL,x,y,0,0,SWP_NOSIZE|SWP_NOZORDER|SWP_NOACTIVATE))return;
    mirrorArranged=TRUE;
    if(!mirrorControls) ShowWindow(launcher,SW_MINIMIZE);
}

static HANDLE wifiProbe;
static HANDLE actionProcess;
static BOOL usbAuto,usbAttempted,usbCheckTimedOut,usbCheckStale;
static HANDLE usbCheck,usbOutput;
static int lastUsbState=-1;
static ULONGLONG usbCheckStarted;
static unsigned usbAbsentSamples;
static ULONGLONG actionStarted;
static const ULONGLONG actionTimeoutMs=10000;
static void enable_actions(HWND w,BOOL enabled){
    for(int id=135;id<=139;id++) EnableWindow(GetDlgItem(w,id),enabled);
}
#define WM_WIFI_RESULT (WM_APP+12)
struct Probe { HWND window; wchar_t host[32]; wchar_t path[96]; };
static BOOL german;
static BOOL trayEnabled,trayAdded;
static UINT taskbarCreated,activateMessage;
static BOOL backgroundStart;
static const wchar_t *instanceProperty=L"TetherlumeDesktop.MainWindow.1";
#define WM_TRAY (WM_APP+13)
#define TRAY_OPEN 201
#define TRAY_EXIT 202
static HFONT headingFont;
static HBRUSH backgroundBrush;
static HBRUSH headerBrush;
static HBRUSH statusBrush;
static const wchar_t *tr(const wchar_t *en,const wchar_t *de) { return german ? de : en; }
/* Keep the dialog alive only when the user explicitly enables tray mode. */
static BOOL tray_icon(HWND w,DWORD op){
    NOTIFYICONDATAW n={0};n.cbSize=sizeof(n);n.hWnd=w;n.uID=1;
    n.uFlags=NIF_MESSAGE|NIF_ICON|NIF_TIP;n.uCallbackMessage=WM_TRAY;
    n.hIcon=LoadIconW(GetModuleHandleW(NULL),MAKEINTRESOURCEW(1));
    StringCchCopyW(n.szTip,ARRAYSIZE(n.szTip),L"Tetherlume Desktop");
    return Shell_NotifyIconW(op,&n);
}
static void tray_restore(HWND w){
    ShowWindow(w,SW_RESTORE);SetForegroundWindow(w);
}
static void tray_menu(HWND w){
    HMENU menu=CreatePopupMenu();if(!menu)return;
    AppendMenuW(menu,MF_STRING,TRAY_OPEN,tr(L"Open Tetherlume",L"Tetherlume öffnen"));
    AppendMenuW(menu,MF_STRING,TRAY_EXIT,tr(L"Exit Tetherlume",L"Tetherlume beenden"));
    POINT p;GetCursorPos(&p);SetForegroundWindow(w);
    UINT chosen=TrackPopupMenu(menu,TPM_RETURNCMD|TPM_RIGHTBUTTON,p.x,p.y,0,w,NULL);
    DestroyMenu(menu);PostMessageW(w,WM_NULL,0,0);
    if(chosen==TRAY_OPEN)tray_restore(w);
    if(chosen==TRAY_EXIT){tray_restore(w);SendMessageW(w,WM_CLOSE,0,0);}
}
/* Per-user, opt-in Windows sign-in startup; no service or elevation. */
static BOOL startup_command(wchar_t *out,DWORD count){
    wchar_t exe[MAX_PATH];
    DWORD n=GetModuleFileNameW(NULL,exe,MAX_PATH);
    if(!n || n>=MAX_PATH)return FALSE;
    return SUCCEEDED(StringCchPrintfW(out,count,L"\"%ls\" --background",exe)) && wcslen(out)<=260;
}
static BOOL startup_enabled(void){
    wchar_t expected[MAX_PATH+20],actual[MAX_PATH+20]; DWORD bytes=sizeof(actual);
    if(!startup_command(expected,ARRAYSIZE(expected)) ||
        RegGetValueW(HKEY_CURRENT_USER,runKey,runName,RRF_RT_REG_SZ,NULL,actual,&bytes)!=ERROR_SUCCESS)return FALSE;
    if(_wcsicmp(actual,expected)==0)return TRUE;
    /* Migrate the previous visible startup command without enabling startup for new users. */
    wchar_t *suffix=wcsrchr(expected,L' ');
    if(!suffix)return FALSE;
    *suffix=0;
    if(_wcsicmp(actual,expected)!=0)return FALSE;
    *suffix=L' ';
    RegSetKeyValueW(HKEY_CURRENT_USER,runKey,runName,REG_SZ,expected,(DWORD)((wcslen(expected)+1)*sizeof(wchar_t)));
    return TRUE;
}
static BOOL set_startup(BOOL enabled){
    if(enabled){
        wchar_t cmd[MAX_PATH+20];
        if(!startup_command(cmd,ARRAYSIZE(cmd)))return FALSE;
        return RegSetKeyValueW(HKEY_CURRENT_USER,runKey,runName,REG_SZ,cmd,(DWORD)((wcslen(cmd)+1)*sizeof(wchar_t)))==ERROR_SUCCESS;
    }
    HKEY key;
    LONG result=RegOpenKeyExW(HKEY_CURRENT_USER,runKey,0,KEY_SET_VALUE,&key);
    if(result==ERROR_FILE_NOT_FOUND)return TRUE;
    if(result!=ERROR_SUCCESS)return FALSE;
    result=RegDeleteValueW(key,runName);RegCloseKey(key);
    return result==ERROR_SUCCESS || result==ERROR_FILE_NOT_FOUND;
}
static void localize(HWND w) {
    SetDlgItemTextW(w,107,tr(L"Wi-Fi first. USB optional.",L"WLAN zuerst. USB optional."));
    SetDlgItemTextW(w,108,tr(L"Connect one unlocked Android device with a data cable. Enable USB debugging and approve access on the device.",L"Verbinde ein entsperrtes Android-Gerät per Datenkabel. Aktiviere USB-Debugging und bestätige den Zugriff."));
    SetDlgItemTextW(w,101,tr(L"Turn off phone screen on launch",L"Handydisplay beim Start ausschalten"));
    SetDlgItemTextW(w,102,tr(L"Open device",L"Gerät öffnen"));
    SetDlgItemTextW(w,103,tr(L"Record MP4 ...",L"MP4 aufnehmen ..."));
    SetDlgItemTextW(w,104,tr(L"Help",L"Hilfe"));
    SetDlgItemTextW(w,109,tr(L"Language / Sprache",L"Sprache / Language"));
    SetDlgItemTextW(w,113,tr(L"by MOLITOR | Marcel Molitor | Developed in Germany | Local USB connection",L"by MOLITOR | Marcel Molitor | Entwickelt in Deutschland | Lokale USB-Verbindung"));
    SetDlgItemTextW(w,115,tr(L"DEVICE CONNECTION",L"GERÄTEVERBINDUNG"));
    SetDlgItemTextW(w,116,tr(L"STATUS",L"STATUS"));
    SetDlgItemTextW(w,117,tr(L"Start sharing in Tetherlume Android and paste its local link here.",L"Starte die Bildschirmfreigabe in Tetherlume Android und füge den lokalen Link hier ein."));
    SetDlgItemTextW(w,122,tr(L"Paste link",L"Link einfügen"));
    SetDlgItemTextW(w,124,tr(L"Test connection",L"Verbindung testen"));
    SetDlgItemTextW(w,123,tr(L"Wi-Fi help",L"WLAN-Hilfe"));
    SetDlgItemTextW(w,119,tr(L"Open Wi-Fi screen",L"WLAN-Bildschirm öffnen"));
    SetDlgItemTextW(w,120,tr(L"Android app",L"Android-App"));
    SetDlgItemTextW(w,121,tr(L"USB control (optional)",L"USB-Steuerung (optional)"));
    SetDlgItemTextW(w,113,tr(L"by MOLITOR | Marcel Molitor | Developed in Germany | Local connection",L"by MOLITOR | Marcel Molitor | Entwickelt in Deutschland | Lokale Verbindung"));
    SetDlgItemTextW(w,125,tr(L"USB display mode",L"USB-Anzeigemodus"));
    HWND combo=GetDlgItem(w,126);
    SendMessageW(combo,CB_RESETCONTENT,0,0);
    SendMessageW(combo,CB_ADDSTRING,0,(LPARAM)tr(L"Normal window",L"Normales Fenster"));
    SendMessageW(combo,CB_ADDSTRING,0,(LPARAM)tr(L"Large phone view",L"Große Smartphone-Ansicht"));
    SendMessageW(combo,CB_ADDSTRING,0,(LPARAM)tr(L"Fullscreen",L"Vollbild"));
    SendMessageW(combo,CB_ADDSTRING,0,(LPARAM)tr(L"Always on top",L"Immer im Vordergrund"));
    SendMessageW(combo,CB_ADDSTRING,0,(LPARAM)tr(L"Compact borderless view",L"Kompakte randlose Ansicht"));
    SendMessageW(combo,CB_SETCURSEL,mirrorMode,0);
    SetDlgItemTextW(w,143,tr(L"USB video quality",L"USB-Bildqualität"));
    SetDlgItemTextW(w,145,tr(L"Forward phone audio",L"Handyton übertragen"));
    SetDlgItemTextW(w,146,tr(L"Paired Wi-Fi debugging address (IP:port)",L"Gekoppelte WLAN-Debugging-Adresse (IP:Port)"));
    SetDlgItemTextW(w,148,tr(L"Connect Wi-Fi",L"WLAN verbinden"));
    HWND quality=GetDlgItem(w,144);
    SendMessageW(quality,CB_RESETCONTENT,0,0);
    SendMessageW(quality,CB_ADDSTRING,0,(LPARAM)tr(L"Performance (1024 px / 4 Mbps)",L"Performance (1024 px / 4 Mbit/s)"));
    SendMessageW(quality,CB_ADDSTRING,0,(LPARAM)tr(L"Balanced (12 Mbps)",L"Ausgewogen (12 Mbit/s)"));
    SendMessageW(quality,CB_ADDSTRING,0,(LPARAM)tr(L"High quality (20 Mbps)",L"Hohe Qualität (20 Mbit/s)"));
    SendMessageW(quality,CB_ADDSTRING,0,(LPARAM)tr(L"Economy (800 px / 2 Mbps)",L"Sparmodus (800 px / 2 Mbit/s)"));
    SendMessageW(quality,CB_SETCURSEL,videoProfile,0);
    SetDlgItemTextW(w,127,tr(L"Keep control center open",L"Kontrollzentrum geöffnet lassen"));
    SetDlgItemTextW(w,128,tr(L"Show device",L"Handy anzeigen"));
    SetDlgItemTextW(w,129,tr(L"End session",L"Verbindung beenden"));
    SetDlgItemTextW(w,130,tr(L"Alt+F fullscreen, Alt+W fit window, Alt+H home, Alt+B back.",L"Alt+F Vollbild, Alt+W Fenster anpassen, Alt+H Home, Alt+B zurück."));
    SetDlgItemTextW(w,131,tr(L"SMARTPHONE VIEW",L"SMARTPHONE-ANSICHT"));
    SetDlgItemTextW(w,133,tr(L"Connect via USB to start the live view.",L"Per USB verbinden, um die Live-Ansicht zu starten."));
    SetDlgItemTextW(w,134,tr(L"QUICK ACTIONS",L"SCHNELLAKTIONEN"));
    SetDlgItemTextW(w,135,tr(L"Back",L"Zurück"));
    SetDlgItemTextW(w,136,tr(L"Home",L"Home"));
    SetDlgItemTextW(w,137,tr(L"Recent apps",L"Letzte Apps"));
    SetDlgItemTextW(w,138,L"−");
    SetDlgItemTextW(w,139,L"+");
    SetDlgItemTextW(w,140,tr(L"Auto-open USB device",L"USB-Gerät automatisch öffnen"));
    SetDlgItemTextW(w,141,tr(L"Start with Windows",L"Mit Windows starten"));
    SetDlgItemTextW(w,142,tr(L"Minimize to notification area",L"In Infobereich minimieren"));
    CheckRadioButton(w,110,111,german?111:110);
}
static void status(HWND w, const wchar_t *s) {
    wchar_t current[1024];
    HWND label=GetDlgItem(w,105);
    if(!label)return;
    current[0]=0;
    GetWindowTextW(label,current,ARRAYSIZE(current));
    if(wcscmp(current,s)!=0)SetWindowTextW(label,s);
}

/* Accept only the application's private IPv4 HTTP session URL. No shell command. */
static BOOL wifi_url(const wchar_t *url) {
    unsigned a,b,c,d; int n=0;
    if (swscanf(url,L"http://%u.%u.%u.%u:8080/?k=%n",&a,&b,&c,&d,&n)!=4 || n<=0) return FALSE;
    if(a>255||b>255||c>255||d>255) return FALSE;
    wchar_t canonical[80];
    if(FAILED(StringCchPrintfW(canonical,80,L"http://%u.%u.%u.%u:8080/?k=",a,b,c,d)) || wcsncmp(url,canonical,wcslen(canonical))!=0) return FALSE;
    if(!(a==10||(a==192&&b==168)||(a==172&&b>=16&&b<=31))) return FALSE;
    const wchar_t *key=url+n; size_t len=wcslen(key);
    if(len!=32) return FALSE;
    for(size_t i=0;i<len;i++){wchar_t x=key[i];if(!((x>=L'0'&&x<=L'9')||(len==32&&((x>=L'A'&&x<=L'Z')||(x>=L'a'&&x<=L'z')||x==L'-'||x==L'_'))))return FALSE;}
    return TRUE;
}
static unsigned __stdcall probe_worker(void *arg) {
    struct Probe *p=arg;
    HINTERNET h=WinHttpOpen(L"Tetherlume Desktop",WINHTTP_ACCESS_TYPE_NO_PROXY,NULL,NULL,0);
    HINTERNET c=NULL,r=NULL; DWORD result=0, code=0, bytes=sizeof(code);
    if(h){
        WinHttpSetTimeouts(h,2000,2000,2000,2500);
        c=WinHttpConnect(h,p->host,8080,0);
        if(c) r=WinHttpOpenRequest(c,L"GET",p->path,NULL,WINHTTP_NO_REFERER,WINHTTP_DEFAULT_ACCEPT_TYPES,0);
        if(r){
            DWORD redirect=WINHTTP_OPTION_REDIRECT_POLICY_NEVER;
            if(WinHttpSetOption(r,WINHTTP_OPTION_REDIRECT_POLICY,&redirect,sizeof(redirect)) &&
               WinHttpSendRequest(r,WINHTTP_NO_ADDITIONAL_HEADERS,0,WINHTTP_NO_REQUEST_DATA,0,0,0) &&
               WinHttpReceiveResponse(r,NULL) &&
               WinHttpQueryHeaders(r,WINHTTP_QUERY_STATUS_CODE|WINHTTP_QUERY_FLAG_NUMBER,WINHTTP_HEADER_NAME_BY_INDEX,&code,&bytes,WINHTTP_NO_HEADER_INDEX)) result=code;
        }
    }
    if(r) WinHttpCloseHandle(r); if(c) WinHttpCloseHandle(c); if(h) WinHttpCloseHandle(h);
    HWND w=p->window; SecureZeroMemory(p,sizeof(*p)); HeapFree(GetProcessHeap(),0,p);
    PostMessageW(w,WM_WIFI_RESULT,result,0);
    return 0;
}
static void test_wifi(HWND w) {
    if(wifiProbe) return;
    wchar_t url[256]; GetDlgItemTextW(w,118,url,256);
    if(!wifi_url(url)){status(w,tr(L"Paste the complete session link first.",L"Zuerst den vollständigen Sitzungslink einfügen."));return;}
    struct Probe *p=HeapAlloc(GetProcessHeap(),HEAP_ZERO_MEMORY,sizeof(*p));
    if(!p){status(w,tr(L"Not enough memory.",L"Nicht genügend Speicher."));return;}
    p->window=w;
    const wchar_t *end=wcschr(url+7,L':');
    StringCchCopyNW(p->host,32,url+7,end-(url+7));
    StringCchCopyW(p->path,96,end+5);
    SecureZeroMemory(url,sizeof(url));
    wifiProbe=(HANDLE)_beginthreadex(NULL,0,probe_worker,p,0,NULL);
    if(!wifiProbe){HeapFree(GetProcessHeap(),0,p);status(w,tr(L"Test could not start.",L"Test konnte nicht gestartet werden."));return;}
    EnableWindow(GetDlgItem(w,124),FALSE);
    status(w,tr(L"Checking local Wi-Fi connection…",L"Lokale WLAN-Verbindung wird geprüft…"));
}
static void paste_wifi(HWND w) {
    if(!OpenClipboard(w)){status(w,tr(L"Clipboard unavailable.",L"Zwischenablage nicht verfügbar."));return;}
    HANDLE data=GetClipboardData(CF_UNICODETEXT);
    wchar_t url[256]=L"";
    if(data){const wchar_t *v=GlobalLock(data);if(v){SIZE_T bytes=GlobalSize(data);size_t max=bytes/sizeof(wchar_t),i=0;while(i<max&&i<255&&v[i]){url[i]=v[i];i++;}url[i]=0;GlobalUnlock(data);}}
    CloseClipboard();
    if(!wifi_url(url)){status(w,tr(L"No valid private session link in clipboard.",L"Kein gültiger privater Sitzungslink in der Zwischenablage."));return;}
    SetDlgItemTextW(w,118,url);
    status(w,tr(L"Link ready. Open Wi-Fi screen to connect.",L"Link bereit. WLAN-Bildschirm öffnen, um zu verbinden."));
}
static void open_wifi(HWND w) {
    wchar_t url[512];
    GetDlgItemTextW(w,118,url,512);
    if(!wifi_url(url)){status(w,tr(L"Paste the full local link from the Android app.",L"Bitte den vollständigen lokalen Link aus der Android-App einfügen."));return;}
    INT_PTR result=(INT_PTR)ShellExecuteW(w,L"open",url,NULL,NULL,SW_SHOWNORMAL);
    if(result<=32){status(w,tr(L"Could not open browser.",L"Browser konnte nicht geöffnet werden."));return;}
    SetDlgItemTextW(w,118,L"");
    status(w,tr(L"Browser requested. HTTP is not encrypted. Use trusted Wi-Fi only.",L"Browser angefordert. HTTP ist unverschlüsselt. Nur privates WLAN nutzen."));
}
static BOOL executable(wchar_t *out, DWORD size) {
    wchar_t local[32768];
    DWORD n = GetModuleFileNameW(NULL, local, 32768);
    if (n && n < 32768) {
        wchar_t *slash = wcsrchr(local, L'\\');
        if (slash) {
            slash[1] = 0;
            if (SUCCEEDED(StringCchCatW(local,32768,L"scrcpy\\scrcpy.exe")) &&
                GetFileAttributesW(local) != INVALID_FILE_ATTRIBUTES &&
                SUCCEEDED(StringCchCopyW(out,size,local))) return TRUE;
        }
    }
    wchar_t path[32768];
    DWORD len = GetEnvironmentVariableW(L"PATH",path,32768);
    if (!len || len >= 32768) return FALSE;
    len = SearchPathW(path,L"scrcpy.exe",NULL,size,out,NULL);
    return len > 0 && len < size;
}
/* Use the bundled ADB with fixed key codes and USB-only selection. Never invoke a shell. */
static void android_action(HWND w,int id){
    if(!session || !mirrorArranged || mirrorClosing || !IsWindow(mirrorWindow) || actionProcess) return;
    const int keys[]={4,3,187,25,24};
    if(id<135||id>139)return;
    wchar_t exe[32768],cmd[32768];
    if(!executable(exe,32768))return;
    wchar_t *slash=wcsrchr(exe,L'\\');
    if(!slash)return;
    size_t remaining=32768-(size_t)(slash+1-exe);
    if(FAILED(StringCchCopyW(slash+1,remaining,L"adb.exe")) || GetFileAttributesW(exe)==INVALID_FILE_ATTRIBUTES){
        status(w,tr(L"Bundled ADB not found.",L"Mitgeliefertes ADB nicht gefunden."));return;
    }
    if(nativeWifiSession){
        if(!sessionEndpoint[0] || FAILED(StringCchPrintfW(cmd,32768,L"\"%ls\" -s %ls shell input keyevent %d",exe,sessionEndpoint,keys[id-135])))return;
    }else if(FAILED(StringCchPrintfW(cmd,32768,L"\"%ls\" -d shell input keyevent %d",exe,keys[id-135])))return;
    SECURITY_ATTRIBUTES sa={sizeof(sa),NULL,TRUE};
    HANDLE log=CreateFileW(L"NUL",GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    HANDLE input=CreateFileW(L"NUL",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    STARTUPINFOW si={0};si.cb=sizeof(si);si.dwFlags=STARTF_USESTDHANDLES;si.hStdOutput=si.hStdError=log;si.hStdInput=input;
    PROCESS_INFORMATION pi={0};
    BOOL ok=log!=INVALID_HANDLE_VALUE && input!=INVALID_HANDLE_VALUE && CreateProcessW(exe,cmd,NULL,NULL,TRUE,CREATE_NO_WINDOW,NULL,NULL,&si,&pi);
    if(log!=INVALID_HANDLE_VALUE)CloseHandle(log);
    if(input!=INVALID_HANDLE_VALUE)CloseHandle(input);
    if(!ok){status(w,tr(L"Could not send Android command.",L"Android-Befehl konnte nicht gestartet werden."));return;}
    CloseHandle(pi.hThread);actionProcess=pi.hProcess;actionStarted=GetTickCount64();enable_actions(w,FALSE);SetTimer(w,2,200,NULL);
}
static void refresh(HWND w) {
    enable_actions(w,FALSE);
    wchar_t exe[32768];
    BOOL found = executable(exe,32768);
    EnableWindow(GetDlgItem(w,102),found);
    EnableWindow(GetDlgItem(w,103),found);
    status(w,found ? tr(L"Ready for Wi-Fi sharing or optional USB control.",L"Bereit für WLAN-Freigabe oder optionale USB-Steuerung.") :
        tr(L"Wi-Fi available independently. For USB, reinstall scrcpy using setup.",L"WLAN unabhängig nutzbar. Für USB bitte das Setup erneut ausführen."));
}
/* Restrict native WLAN connections to explicit private IPv4 endpoints.
   Pairing is performed separately using Android's authorization flow. */
static BOOL private_endpoint(const wchar_t *input){
    unsigned a,b,c,d,p;int n=0;
    if(swscanf(input,L"%u.%u.%u.%u:%u%n",&a,&b,&c,&d,&p,&n)!=5 || n<=0 || input[n])return FALSE;
    if(a>255||b>255||c>255||d>255||p<1||p>65535)return FALSE;
    if(!(a==10||(a==192&&b==168)||(a==172&&b>=16&&b<=31)))return FALSE;
    wchar_t canonical[32];
    return SUCCEEDED(StringCchPrintfW(canonical,ARRAYSIZE(canonical),L"%u.%u.%u.%u:%u",a,b,c,d,p)) && wcscmp(input,canonical)==0;
}
static void launch_transport(HWND w, BOOL record, const wchar_t *endpoint) {
    /* Discard any probe initiated before this explicit session attempt. */
    if(usbCheck)usbCheckStale=TRUE;
    usbAbsentSamples=0;
    if(actionProcess || wifiProbe)return;
    wchar_t exe[32768], cmd[32768], output[MAX_PATH] = L"";
    if (session || !executable(exe,32768)) { if (!session) refresh(w); return; }
    wchar_t transport[96]=L" --select-usb";
    if(endpoint){if(!private_endpoint(endpoint))return; if(FAILED(StringCchPrintfW(transport,ARRAYSIZE(transport),L" --tcpip=%ls",endpoint)))return;}
    if (record) {
        SYSTEMTIME t; GetLocalTime(&t);
        StringCchPrintfW(output,MAX_PATH,L"Android-%04u-%02u-%02u_%02u-%02u-%02u.mp4",
            t.wYear,t.wMonth,t.wDay,t.wHour,t.wMinute,t.wSecond);
        OPENFILENAMEW file = {0}; file.lStructSize=sizeof(file); file.hwndOwner=w;
        file.lpstrFilter=L"MP4-Video (*.mp4)\0*.mp4\0"; file.lpstrFile=output;
        file.nMaxFile=MAX_PATH; file.lpstrDefExt=L"mp4"; file.lpstrTitle=tr(L"Save MP4 recording",L"MP4-Aufnahme speichern");
        file.Flags=OFN_OVERWRITEPROMPT|OFN_PATHMUSTEXIST|OFN_NOCHANGEDIR|OFN_DONTADDTORECENT;
        if (!GetSaveFileNameW(&file)) return;
    }
    BOOL dark = IsDlgButtonChecked(w,101)==BST_CHECKED;
    /* Ask scrcpy itself to fit the initial video, rather than deriving the
       aspect ratio from a potentially letterboxed Windows client rectangle. */
    wchar_t displayOptions[256]=L"";
    MONITORINFO displayMonitor={sizeof(displayMonitor)};
    int targetHeight=720;
    if(GetMonitorInfoW(MonitorFromWindow(w,MONITOR_DEFAULTTONEAREST),&displayMonitor)){
        int available=displayMonitor.rcWork.bottom-displayMonitor.rcWork.top;
        targetHeight=available>160?available-96:available;
    }
    if(targetHeight<120)targetHeight=120;
    if(mirrorMode==1 || mirrorMode==4){
        if(mirrorMode==4)targetHeight=MulDiv(targetHeight,75,100);
        StringCchPrintfW(displayOptions,256,L" --window-height=%d%ls",targetHeight,mirrorMode==4?L" --window-borderless":L"");
    }else if(mirrorMode==2)StringCchCopyW(displayOptions,256,L" --fullscreen");
    else if(mirrorMode==3)StringCchPrintfW(displayOptions,256,L" --always-on-top --window-height=%d",targetHeight<560?targetHeight:560);

    if (FAILED(StringCchPrintfW(cmd,32768,L"\"%ls\" --no-clipboard-autosync --window-title=Tetherlume%ls%ls%ls%ls%ls%ls%ls%ls",exe,
        transport,forwardAudio?L"":L" --no-audio",video_options(videoProfile),displayOptions,
        dark?L" --turn-screen-off":L"", record?L" --record=\"":L"", output,record?L"\"":L""))) {
        status(w,tr(L"The file path is too long.",L"Der Dateipfad ist zu lang.")); return;
    }
    SECURITY_ATTRIBUTES sa={sizeof(sa),NULL,TRUE};
    HANDLE log=CreateFileW(L"NUL",GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    HANDLE input=CreateFileW(L"NUL",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    STARTUPINFOW si={0}; si.cb=sizeof(si); si.dwFlags=STARTF_USESTDHANDLES;
    si.hStdOutput=si.hStdError=log; si.hStdInput=input;
    PROCESS_INFORMATION pi={0};
    BOOL ok=log!=INVALID_HANDLE_VALUE && input!=INVALID_HANDLE_VALUE &&
        CreateProcessW(exe,cmd,NULL,NULL,TRUE,CREATE_NO_WINDOW,NULL,NULL,&si,&pi);
    if (log!=INVALID_HANDLE_VALUE) CloseHandle(log);
    if (input!=INVALID_HANDLE_VALUE) CloseHandle(input);
    if (!ok) { status(w,tr(L"Could not launch scrcpy.",L"scrcpy konnte nicht gestartet werden.")); return; }
    CloseHandle(pi.hThread); session=pi.hProcess; nativeWifiSession=endpoint!=NULL; sessionEndpoint[0]=0; if(endpoint)StringCchCopyW(sessionEndpoint,ARRAYSIZE(sessionEndpoint),endpoint); mirrorArranged=FALSE; mirrorRecord=record; mirrorClosing=FALSE; mirrorCloseStarted=0; mirrorCloseNotice=FALSE; mirrorReadyAnnounced=FALSE; desktopDocked=FALSE;
    EnableWindow(GetDlgItem(w,102),FALSE); EnableWindow(GetDlgItem(w,103),FALSE);
    EnableWindow(GetDlgItem(w,148),FALSE); EnableWindow(GetDlgItem(w,147),FALSE);
    EnableWindow(GetDlgItem(w,127),FALSE);
    EnableWindow(GetDlgItem(w,145),FALSE); EnableWindow(GetDlgItem(w,144),FALSE); EnableWindow(GetDlgItem(w,126),FALSE); EnableWindow(GetDlgItem(w,110),FALSE); EnableWindow(GetDlgItem(w,111),FALSE);
    status(w, record ? tr(L"Recording started. Close the device window to finalize the MP4 file.",L"Aufnahme gestartet. Schließe das Gerätefenster, um die MP4-Datei fertigzustellen.") :
        tr(L"scrcpy started. Approve USB debugging on your device if prompted.",L"scrcpy gestartet. Bestätige bei Bedarf USB-Debugging auf dem Gerät."));
    SetTimer(w,1,500,NULL);
}
static void launch(HWND w,BOOL record){launch_transport(w,record,NULL);}
static void launch_wifi_native(HWND w){
    wchar_t endpoint[64];
    if(session || actionProcess)return;
    GetDlgItemTextW(w,147,endpoint,ARRAYSIZE(endpoint));
    if(!private_endpoint(endpoint)){
        status(w,tr(L"Enter a private IPv4 debugging address and port.",L"Private IPv4-Debugging-Adresse mit Port eingeben."));
        return;
    }
    launch_transport(w,FALSE,endpoint);
}
/* Only an explicit no-device result rearms automatic launch. Other failures
   may be transient or caused by authorization, multiple devices, or ADB. */
enum UsbState { USB_READY,USB_ABSENT,USB_UNAUTHORIZED,USB_OFFLINE,USB_MULTIPLE,USB_ERROR,USB_TIMEOUT };
static enum UsbState classify_usb(DWORD code,const char *output){
    if(strstr(output,"unauthorized"))return USB_UNAUTHORIZED;
    if(strstr(output,"offline"))return USB_OFFLINE;
    if(strstr(output,"more than one") || strstr(output,"multiple devices"))return USB_MULTIPLE;
    if(code!=0 && (strstr(output,"no devices/emulators found") || strstr(output,"no devices found")))return USB_ABSENT;
    if(code==0 && (strcmp(output,"device")==0 || strcmp(output,"device\n")==0 || strcmp(output,"device\r\n")==0))return USB_READY;
    return USB_ERROR;
}
static BOOL endpoint_self_test(void){
    const wchar_t *valid[]={L"10.0.0.1:5555",L"172.16.0.1:1",L"172.31.255.254:65535",L"192.168.1.2:37001"};
    const wchar_t *invalid[]={L"",L"8.8.8.8:5555",L"127.0.0.1:5555",L"172.15.0.1:5555",L"172.32.0.1:5555",L"192.168.1.256:5555",L"192.168.1.2:0",L"192.168.1.2:65536",L"192.168.01.2:5555",L"192.168.1.2:5555 ",L" 192.168.1.2:5555",L"192.168.1.2:5555 --no-control",L"192.168.1.2:+5555",L"192.168.1.2",L"http://192.168.1.2:5555"};
    for(size_t i=0;i<ARRAYSIZE(valid);i++)if(!private_endpoint(valid[i]))return FALSE;
    for(size_t i=0;i<ARRAYSIZE(invalid);i++)if(private_endpoint(invalid[i]))return FALSE;
    return TRUE;
}
static int usb_self_test(void){
    return !(endpoint_self_test() &&
        classify_usb(0,"device\r\n")==USB_READY &&
        classify_usb(1,"adb: no devices/emulators found")==USB_ABSENT &&
        classify_usb(1,"error: device unauthorized.")==USB_UNAUTHORIZED &&
        classify_usb(1,"error: device offline")==USB_OFFLINE &&
        classify_usb(1,"error: more than one device/emulator")==USB_MULTIPLE &&
        classify_usb(1,"unknown failure")==USB_ERROR &&
        classify_usb(0,"not a device")==USB_ERROR);
}
static void usb_status(HWND w,enum UsbState state){
    if(lastUsbState==(int)state)return;
    lastUsbState=state;
    switch(state){
    case USB_READY: status(w,tr(L"USB device authorized.",L"USB-Gerät autorisiert."));break;
    case USB_ABSENT: status(w,tr(L"Waiting for Android USB device.",L"Warte auf Android-USB-Gerät."));break;
    case USB_UNAUTHORIZED: status(w,tr(L"Unlock phone and approve USB debugging.",L"Handy entsperren und USB-Debugging bestätigen."));break;
    case USB_OFFLINE: status(w,tr(L"USB device offline. Check cable and reconnect.",L"USB-Gerät offline. Kabel prüfen und neu verbinden."));break;
    case USB_MULTIPLE: status(w,tr(L"Connect only one USB Android device.",L"Nur ein Android-Gerät per USB verbinden."));break;
    case USB_TIMEOUT: status(w,tr(L"USB check timed out. Retrying.",L"USB-Prüfung dauerte zu lange. Neuer Versuch."));break;
    default: status(w,tr(L"USB check failed. Check ADB and cable.",L"USB-Prüfung fehlgeschlagen. ADB und Kabel prüfen."));break;
    }
}
static void poll_usb(HWND w) {
    if(usbCheck){
        DWORD state=WaitForSingleObject(usbCheck,0);
        if(state==WAIT_TIMEOUT){
            if(!usbCheckTimedOut && GetTickCount64()-usbCheckStarted>=5000){
                usbCheckTimedOut=TRUE;
                TerminateProcess(usbCheck,1460);
            }
            return;
        }
        DWORD code=1,available=0,got=0;
        BOOL valid=state==WAIT_OBJECT_0 && GetExitCodeProcess(usbCheck,&code);
        char output[2048]={0};
        if(usbOutput && PeekNamedPipe(usbOutput,NULL,0,NULL,&available,NULL) && available){
            if(available>=sizeof(output))available=sizeof(output)-1;
            if(ReadFile(usbOutput,output,available,&got,NULL))output[got]=0;
        }
        if(usbOutput){CloseHandle(usbOutput);usbOutput=NULL;}
        CloseHandle(usbCheck);usbCheck=NULL;
        if(usbCheckStale || !usbAuto || session || actionProcess || wifiProbe || !valid){usbAbsentSamples=0;return;}
        enum UsbState result=usbCheckTimedOut?USB_TIMEOUT:classify_usb(code,output);
        usb_status(w,result);
        if(result==USB_READY){
            usbAbsentSamples=0;
            if(!usbAttempted && !actionProcess){
                usbAttempted=TRUE;
                launch(w,FALSE);
            }
        }else if(result==USB_ABSENT){
            if(usbAbsentSamples<2 && ++usbAbsentSamples==2)usbAttempted=FALSE;
        }else usbAbsentSamples=0;
        return;
    }
    if(!usbAuto || session || actionProcess || wifiProbe)return;
    wchar_t exe[32768],cmd[32768];
    if(!executable(exe,32768)){usb_status(w,USB_ERROR);return;}
    wchar_t *slash=wcsrchr(exe,L'\\');
    if(!slash || FAILED(StringCchCopyW(slash+1,32768-(size_t)(slash+1-exe),L"adb.exe")) || GetFileAttributesW(exe)==INVALID_FILE_ATTRIBUTES){usb_status(w,USB_ERROR);return;}
    if(FAILED(StringCchPrintfW(cmd,32768,L"\"%ls\" -d get-state",exe)))return;
    SECURITY_ATTRIBUTES sa={sizeof(sa),NULL,TRUE};
    HANDLE readPipe=NULL,writePipe=NULL;
    if(!CreatePipe(&readPipe,&writePipe,&sa,4096)){usb_status(w,USB_ERROR);return;}
    if(!SetHandleInformation(readPipe,HANDLE_FLAG_INHERIT,0)){CloseHandle(readPipe);CloseHandle(writePipe);return;}
    HANDLE input=CreateFileW(L"NUL",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    STARTUPINFOW si={0};si.cb=sizeof(si);si.dwFlags=STARTF_USESTDHANDLES;
    si.hStdOutput=si.hStdError=writePipe;si.hStdInput=input;
    PROCESS_INFORMATION pi={0};
    BOOL ok=input!=INVALID_HANDLE_VALUE && CreateProcessW(exe,cmd,NULL,NULL,TRUE,CREATE_NO_WINDOW,NULL,NULL,&si,&pi);
    CloseHandle(writePipe);
    if(input!=INVALID_HANDLE_VALUE)CloseHandle(input);
    if(ok){CloseHandle(pi.hThread);usbCheck=pi.hProcess;usbOutput=readPipe;usbCheckStarted=GetTickCount64();usbCheckTimedOut=FALSE;usbCheckStale=FALSE;}
    else{CloseHandle(readPipe);usb_status(w,USB_ERROR);}
}
static void style_buttons(HWND w) {
    const int ids[]={102,103,104,119,120,122,123,124,128,129,135,136,137,138,139,148};
    for(size_t i=0;i<sizeof(ids)/sizeof(ids[0]);i++){
        HWND b=GetDlgItem(w,ids[i]);
        if(!b)continue;
        LONG_PTR style=GetWindowLongPtrW(b,GWL_STYLE);
        SetWindowLongPtrW(b,GWL_STYLE,(style & ~(LONG_PTR)BS_TYPEMASK)|BS_OWNERDRAW);
        InvalidateRect(b,NULL,TRUE);
    }
}
static BOOL draw_button(DRAWITEMSTRUCT *d) {
    if(d->CtlType!=ODT_BUTTON || !backgroundBrush) return FALSE;
    HDC dc=d->hDC; RECT r=d->rcItem; FillRect(dc,&r,backgroundBrush);
    BOOL primary=d->CtlID==119||d->CtlID==102||d->CtlID==148;
    BOOL stop=d->CtlID==129;
    BOOL disabled=(d->itemState & ODS_DISABLED)!=0, pressed=(d->itemState & ODS_SELECTED)!=0;
    COLORREF bg=disabled?RGB(226,232,240):stop?(pressed?RGB(153,27,27):RGB(185,28,28)):primary?(pressed?RGB(29,78,216):RGB(37,99,235)):(pressed?RGB(219,234,254):RGB(255,255,255));
    COLORREF fg=disabled?RGB(100,116,139):(primary||stop)?RGB(255,255,255):RGB(11,22,40);
    HBRUSH b=CreateSolidBrush(bg); HPEN p=CreatePen(PS_SOLID,1,(primary||stop)&&!disabled?bg:RGB(203,213,225));
    if(!b||!p){if(b)DeleteObject(b);if(p)DeleteObject(p);return FALSE;}
    HGDIOBJ ob=SelectObject(dc,b),op=SelectObject(dc,p);
    int radius=MulDiv(10,GetDeviceCaps(dc,LOGPIXELSX),96);
    RoundRect(dc,r.left,r.top,r.right,r.bottom,radius,radius);
    SelectObject(dc,ob);SelectObject(dc,op);DeleteObject(b);DeleteObject(p);
    wchar_t label[160];GetWindowTextW(d->hwndItem,label,160);
    SetBkMode(dc,TRANSPARENT);SetTextColor(dc,fg);
    HFONT font=(HFONT)SendMessageW(d->hwndItem,WM_GETFONT,0,0);
    HGDIOBJ oldFont=font?SelectObject(dc,font):NULL;
    int dpi=GetDeviceCaps(dc,LOGPIXELSX); if(dpi<=0)dpi=96;
    RECT t=r;InflateRect(&t,-MulDiv(5,dpi,96),-MulDiv(2,dpi,96));
    DrawTextW(dc,label,-1,&t,DT_CENTER|DT_VCENTER|DT_SINGLELINE|DT_END_ELLIPSIS);
    if(oldFont)SelectObject(dc,oldFont);
    if((d->itemState&ODS_FOCUS) && !(d->itemState&ODS_NOFOCUSRECT)){
        int inset=MulDiv(4,dpi,96);
        InflateRect(&r,-inset,-inset);
        if(r.right>r.left && r.bottom>r.top)DrawFocusRect(dc,&r);
    }
    return TRUE;
}
/* Dashboard view is independent of the phone's scrcpy display mode. */
#define DASH_VIEW 149
static HWND dashboard;
static HHOOK dashboardHook;
static BOOL fullView, layoutReady, viewChanging;
static LONG_PTR normalStyle;
static WINDOWPLACEMENT savedPlacement={sizeof(WINDOWPLACEMENT)};
static RECT baseClient;
static struct {HWND child; RECT rect;} layout[80];
static unsigned layoutCount;
static BOOL CALLBACK capture_layout(HWND child,LPARAM arg){
    HWND w=(HWND)arg;
    if(GetParent(child)!=w || layoutCount>=ARRAYSIZE(layout))return TRUE;
    RECT r;GetWindowRect(child,&r);MapWindowPoints(NULL,w,(POINT*)&r,2);
    wchar_t cls[32];GetClassNameW(child,cls,ARRAYSIZE(cls));
    if(wcscmp(cls,L"ComboBox")==0){
        RECT dropped;
        if(SendMessageW(child,CB_GETDROPPEDCONTROLRECT,0,(LPARAM)&dropped))
            r.bottom=r.top+dropped.bottom-dropped.top;
    }
    layout[layoutCount].child=child;layout[layoutCount++].rect=r;
    return TRUE;
}
static void resize_dashboard(HWND w){
    if(!layoutReady || IsIconic(w))return;
    RECT r;GetClientRect(w,&r);
    int x=r.right,y=r.bottom;
    if(x<1||y<1||baseClient.right<1||baseClient.bottom<1)return;
    for(unsigned i=0;i<layoutCount;i++){
        RECT a=layout[i].rect;
        int l=MulDiv(a.left,x,baseClient.right),t=MulDiv(a.top,y,baseClient.bottom);
        int right=MulDiv(a.right,x,baseClient.right),bottom=MulDiv(a.bottom,y,baseClient.bottom);
        SetWindowPos(layout[i].child,NULL,l,t,right-l,bottom-t,SWP_NOZORDER|SWP_NOACTIVATE);
    }
    InvalidateRect(w,NULL,TRUE);
}
static void save_dashboard_mode(DWORD mode){
    RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"DashboardView",REG_DWORD,&mode,sizeof(mode));
}
static void toggle_dashboard(HWND w){
    if(!layoutReady || viewChanging)return;
    viewChanging=TRUE;
    if(!fullView){
        MONITORINFO mi={sizeof(mi)};
        if(!GetMonitorInfoW(MonitorFromWindow(w,MONITOR_DEFAULTTONEAREST),&mi) || !GetWindowPlacement(w,&savedPlacement)){viewChanging=FALSE;return;}
        normalStyle=GetWindowLongPtrW(w,GWL_STYLE);
        if(IsZoomed(w))ShowWindow(w,SW_RESTORE);
        fullView=TRUE;
        SetWindowLongPtrW(w,GWL_STYLE,normalStyle & ~(LONG_PTR)(WS_CAPTION|WS_THICKFRAME|WS_SYSMENU|WS_MINIMIZEBOX|WS_MAXIMIZEBOX));
        SetWindowPos(w,NULL,mi.rcMonitor.left,mi.rcMonitor.top,mi.rcMonitor.right-mi.rcMonitor.left,mi.rcMonitor.bottom-mi.rcMonitor.top,SWP_NOZORDER|SWP_FRAMECHANGED|SWP_NOACTIVATE);
    }else{
        fullView=FALSE;
        SetWindowLongPtrW(w,GWL_STYLE,normalStyle);
        SetWindowPos(w,NULL,0,0,0,0,SWP_NOMOVE|SWP_NOSIZE|SWP_NOZORDER|SWP_FRAMECHANGED|SWP_NOACTIVATE);
        SetWindowPlacement(w,&savedPlacement);
    }
    SetDlgItemTextW(w,DASH_VIEW,fullView?tr(L"Exit fullscreen (Esc)",L"Vollbild verlassen (Esc)"):tr(L"Fullscreen (F11)",L"Vollbild (F11)"));
    resize_dashboard(w);
    save_dashboard_mode(fullView?2:IsZoomed(w)?1:0);
    viewChanging=FALSE;
}
static LRESULT CALLBACK dashboard_keys(int code,WPARAM wp,LPARAM lp){
    if(code==MSGF_DIALOGBOX && dashboard){
        MSG *m=(MSG*)lp;
        if(m->message==WM_KEYDOWN && (m->hwnd==dashboard || IsChild(dashboard,m->hwnd))){
            if(m->wParam==VK_F11 || (m->wParam==VK_ESCAPE && fullView)){
                if(!(m->lParam & (1L<<30)))PostMessageW(dashboard,WM_COMMAND,DASH_VIEW,0);
                return 1;
            }
        }
    }
    return CallNextHookEx(dashboardHook,code,wp,lp);
}
static void init_dashboard(HWND w){
    dashboard=w;GetClientRect(w,&baseClient);
    RECT b={505,12,646,37};MapDialogRect(w,&b);
    HWND button=CreateWindowExW(0,L"BUTTON",tr(L"Fullscreen (F11)",L"Vollbild (F11)"),WS_CHILD|WS_VISIBLE|WS_TABSTOP|BS_PUSHBUTTON,b.left,b.top,b.right-b.left,b.bottom-b.top,w,(HMENU)(INT_PTR)DASH_VIEW,GetModuleHandleW(NULL),NULL);
    if(button)SendMessageW(button,WM_SETFONT,SendMessageW(GetDlgItem(w,104),WM_GETFONT,0,0),TRUE);
    /* Keep header labels clear of the new view button. */
    for(int id=107;id<=112;id+=5){
        HWND h=GetDlgItem(w,id);RECT r;GetWindowRect(h,&r);MapWindowPoints(NULL,w,(POINT*)&r,2);
        SetWindowPos(h,NULL,0,0,b.left-r.left-8,r.bottom-r.top,SWP_NOMOVE|SWP_NOZORDER|SWP_NOACTIVATE);
    }
    EnumChildWindows(w,capture_layout,(LPARAM)w);
    layoutReady=TRUE;
    SetWindowLongPtrW(w,GWL_STYLE,GetWindowLongPtrW(w,GWL_STYLE)|WS_THICKFRAME|WS_MAXIMIZEBOX);
    SetWindowPos(w,NULL,0,0,0,0,SWP_NOMOVE|SWP_NOSIZE|SWP_NOZORDER|SWP_FRAMECHANGED);
    dashboardHook=SetWindowsHookExW(WH_MSGFILTER,dashboard_keys,NULL,GetCurrentThreadId());
    if(!backgroundStart)PostMessageW(w,WM_APP+15,0,0);
}
static INT_PTR CALLBACK dialog(HWND w,UINT msg,WPARAM wp,LPARAM lp) {
    (void)lp;
    if (msg==WM_INITDIALOG) {
        SetPropW(w,instanceProperty,(HANDLE)(INT_PTR)1);
        HIGHCONTRASTW hc={sizeof(hc)};
        BOOL highContrast=SystemParametersInfoW(SPI_GETHIGHCONTRAST,sizeof(hc),&hc,0)&&(hc.dwFlags&HCF_HIGHCONTRASTON);
        if(!highContrast){
        backgroundBrush=CreateSolidBrush(RGB(248,250,252));
        headerBrush=CreateSolidBrush(RGB(11,22,40));
        statusBrush=CreateSolidBrush(RGB(219,234,254));
        }
        if(backgroundBrush) style_buttons(w);
        HDC dc=GetDC(w);
        int dpi=dc?GetDeviceCaps(dc,LOGPIXELSY):96;
        if(dc) ReleaseDC(w,dc);
        headingFont=CreateFontW(-MulDiv(19,dpi,72),0,0,0,FW_SEMIBOLD,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,CLEARTYPE_QUALITY,DEFAULT_PITCH,L"Segoe UI");
        if(headingFont) SendDlgItemMessageW(w,112,WM_SETFONT,(WPARAM)headingFont,TRUE);
        HICON icon=LoadIconW(GetModuleHandleW(NULL),MAKEINTRESOURCEW(1));
        SendMessageW(w,WM_SETICON,ICON_BIG,(LPARAM)icon); SendMessageW(w,WM_SETICON,ICON_SMALL,(LPARAM)icon);
        DWORD value=0, size=sizeof(value);
        RegGetValueW(HKEY_CURRENT_USER,settings,L"ScreenOff",RRF_RT_REG_DWORD,NULL,&value,&size);
        CheckDlgButton(w,101,value?BST_CHECKED:BST_UNCHECKED);
        DWORD language=PRIMARYLANGID(GetUserDefaultUILanguage())==LANG_GERMAN?1:0;
        size=sizeof(value);
        if (RegGetValueW(HKEY_CURRENT_USER,settings,L"GermanUI",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS) language=value;
        german=language!=0; size=sizeof(value); if(RegGetValueW(HKEY_CURRENT_USER,settings,L"KeepControls",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS) mirrorControls=value!=0; CheckDlgButton(w,127,mirrorControls?BST_CHECKED:BST_UNCHECKED); EnableWindow(GetDlgItem(w,128),FALSE); EnableWindow(GetDlgItem(w,129),FALSE); size=sizeof(value); if(RegGetValueW(HKEY_CURRENT_USER,settings,L"MirrorMode",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS && value<=4) mirrorMode=(int)value; size=sizeof(value); if(RegGetValueW(HKEY_CURRENT_USER,settings,L"VideoProfile",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS && value<=3) videoProfile=(int)value; size=sizeof(value); forwardAudio=RegGetValueW(HKEY_CURRENT_USER,settings,L"ForwardAudio",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS && value!=0; CheckDlgButton(w,145,forwardAudio?BST_CHECKED:BST_UNCHECKED); localize(w); SendDlgItemMessageW(w,118,EM_LIMITTEXT,255,0); SendDlgItemMessageW(w,147,EM_LIMITTEXT,31,0); size=sizeof(value); usbAuto=RegGetValueW(HKEY_CURRENT_USER,settings,L"UsbAutoOpen",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS && value!=0; CheckDlgButton(w,140,usbAuto?BST_CHECKED:BST_UNCHECKED); SetTimer(w,3,2000,NULL); CheckDlgButton(w,141,startup_enabled()?BST_CHECKED:BST_UNCHECKED); size=sizeof(value); trayEnabled=RegGetValueW(HKEY_CURRENT_USER,settings,L"MinimizeToTray",RRF_RT_REG_DWORD,NULL,&value,&size)==ERROR_SUCCESS && value!=0; CheckDlgButton(w,142,trayEnabled?BST_CHECKED:BST_UNCHECKED); taskbarCreated=RegisterWindowMessageW(L"TaskbarCreated"); if(trayEnabled)trayAdded=tray_icon(w,NIM_ADD); refresh(w); init_dashboard(w); if(backgroundStart)PostMessageW(w,WM_APP+14,0,0); return TRUE;
    }
    if(msg==WM_APP+15){
        DWORD mode=0,size=sizeof(mode);
        RegGetValueW(HKEY_CURRENT_USER,settings,L"DashboardView",RRF_RT_REG_DWORD,NULL,&mode,&size);
        if(mode==1)ShowWindow(w,SW_MAXIMIZE);
        else if(mode==2)toggle_dashboard(w);
        return TRUE;
    }
    if(msg==WM_GETMINMAXINFO && layoutReady && !fullView){
        MINMAXINFO *m=(MINMAXINFO*)lp;
        RECT r=baseClient;AdjustWindowRectEx(&r,(DWORD)GetWindowLongPtrW(w,GWL_STYLE),FALSE,(DWORD)GetWindowLongPtrW(w,GWL_EXSTYLE));
        MONITORINFO mi={sizeof(mi)};
        int width=r.right-r.left,height=r.bottom-r.top;
        if(GetMonitorInfoW(MonitorFromWindow(w,MONITOR_DEFAULTTONEAREST),&mi)){
            int aw=mi.rcWork.right-mi.rcWork.left,ah=mi.rcWork.bottom-mi.rcWork.top;
            if(width>aw)width=aw;if(height>ah)height=ah;
        }
        m->ptMinTrackSize.x=width;m->ptMinTrackSize.y=height;return TRUE;
    }
    if(msg==WM_SIZE && layoutReady && wp!=SIZE_MINIMIZED){
        resize_dashboard(w);
        if(!fullView && !viewChanging && IsWindowVisible(w))save_dashboard_mode(wp==SIZE_MAXIMIZED?1:0);
    }
    if(msg==WM_APP+14){
        if(trayEnabled && trayAdded)ShowWindow(w,SW_HIDE);
        else ShowWindow(w,SW_MINIMIZE);
        return TRUE;
    }
    if(activateMessage && msg==activateMessage){tray_restore(w);return TRUE;}
    if(msg==WM_DESTROY)RemovePropW(w,instanceProperty);
    if(taskbarCreated && msg==taskbarCreated){
        trayAdded=trayEnabled && tray_icon(w,NIM_ADD);
        if(!trayAdded && !IsWindowVisible(w))tray_restore(w);
        return TRUE;
    }
    if(msg==WM_TRAY && wp==1){
        if(lp==WM_LBUTTONUP || lp==WM_LBUTTONDBLCLK)tray_restore(w);
        else if(lp==WM_RBUTTONUP || lp==WM_CONTEXTMENU)tray_menu(w);
        return TRUE;
    }
    if(msg==WM_SYSCOMMAND && (wp&0xfff0)==SC_MINIMIZE && trayEnabled){
        if(!trayAdded)trayAdded=tray_icon(w,NIM_ADD);
        if(trayAdded){ShowWindow(w,SW_HIDE);return TRUE;}
    }
    if (msg==WM_CTLCOLORDLG && backgroundBrush) return (INT_PTR)backgroundBrush;
    if (msg==WM_CTLCOLORSTATIC && backgroundBrush && headerBrush && statusBrush) {
        HDC dc=(HDC)wp;
        int id=GetDlgCtrlID((HWND)lp);
        if(id==112 || id==107) {
            SetTextColor(dc,RGB(255,255,255)); SetBkColor(dc,RGB(11,22,40));
            return (INT_PTR)headerBrush;
        }
        if(id==133){SetTextColor(dc,RGB(226,232,240));SetBkColor(dc,RGB(0,0,0));return (INT_PTR)GetStockObject(BLACK_BRUSH);}
        if(id==105) {
            SetTextColor(dc,RGB(11,22,40)); SetBkColor(dc,RGB(219,234,254));
            return (INT_PTR)statusBrush;
        }
        SetTextColor(dc,RGB(11,22,40)); SetBkColor(dc,RGB(248,250,252));
        return (INT_PTR)backgroundBrush;
    }
    if (msg==WM_ERASEBKGND && backgroundBrush && headerBrush) {
        HDC dc=(HDC)wp; RECT r; GetClientRect(w,&r);
        FillRect(dc,&r,backgroundBrush);
        RECT header={0,0,660,48}; MapDialogRect(w,&header); header.right=r.right; if(layoutReady)header.bottom=MulDiv(header.bottom,r.bottom,baseClient.bottom);
        FillRect(dc,&header,headerBrush);
        RECT accent={0,48,660,50};MapDialogRect(w,&accent);accent.right=r.right; if(layoutReady){accent.top=MulDiv(accent.top,r.bottom,baseClient.bottom);accent.bottom=MulDiv(accent.bottom,r.bottom,baseClient.bottom);}
        HBRUSH blue=CreateSolidBrush(RGB(37,99,235));if(blue){FillRect(dc,&accent,blue);DeleteObject(blue);}
        return TRUE;
    }
    if(msg==WM_DRAWITEM && wp!=114 && draw_button((DRAWITEMSTRUCT*)lp)) return TRUE;
    if (msg==WM_DRAWITEM && wp==114) {
        DRAWITEMSTRUCT *d=(DRAWITEMSTRUCT*)lp;
        RECT flag=d->rcItem; HDC dc=d->hDC;
        int x=flag.left,y=flag.top;
        int width=flag.right-flag.left,height=flag.bottom-flag.top;
        COLORREF colors[]={RGB(20,20,20),RGB(221,32,41),RGB(255,206,0)};
        for(int i=0;i<3;i++){RECT stripe={x,y+i*height/3,x+width,y+(i+1)*height/3}; HBRUSH b=CreateSolidBrush(colors[i]); if(b){FillRect(dc,&stripe,b);DeleteObject(b);}}
        return TRUE;
    }
    if(msg==WM_MOVE && desktopDocked && IsWindow(mirrorWindow) && !IsIconic(w)){
        RECT area,frame; GetWindowRect(GetDlgItem(w,132),&area); GetWindowRect(mirrorWindow,&frame);
        int width=frame.right-frame.left,height=frame.bottom-frame.top;
        SetWindowPos(mirrorWindow,NULL,area.left+(area.right-area.left-width)/2,area.top+(area.bottom-area.top-height)/2,0,0,SWP_NOSIZE|SWP_NOZORDER|SWP_NOACTIVATE);
    }
    if(msg==WM_SIZE && desktopDocked && IsWindow(mirrorWindow)){
        if(wp==SIZE_MINIMIZED) ShowWindow(mirrorWindow,SW_MINIMIZE);
        else if(IsIconic(mirrorWindow)) ShowWindow(mirrorWindow,SW_RESTORE);
    }
    if (msg==WM_DESTROY) {
        if(dashboardHook)UnhookWindowsHookEx(dashboardHook); dashboardHook=NULL; dashboard=NULL; layoutReady=FALSE;
        if(headingFont) DeleteObject(headingFont);
        if(backgroundBrush) DeleteObject(backgroundBrush);
        if(headerBrush) DeleteObject(headerBrush);
        if(statusBrush) DeleteObject(statusBrush);
        return FALSE;
    }
    if (msg==WM_COMMAND) {
        switch (LOWORD(wp)) {
        case DASH_VIEW: toggle_dashboard(w); return TRUE;
        case 110: case 111: {
            german=LOWORD(wp)==111;
            DWORD value=german?1:0;
            RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"GermanUI",REG_DWORD,&value,sizeof(value));
            localize(w);
            SetDlgItemTextW(w,DASH_VIEW,fullView?tr(L"Exit fullscreen (Esc)",L"Vollbild verlassen (Esc)"):tr(L"Fullscreen (F11)",L"Vollbild (F11)"));
            if (!session) refresh(w);
            return TRUE;
        }
        case 135: case 136: case 137: case 138: case 139: android_action(w,LOWORD(wp)); return TRUE;
        case 127: {
            mirrorControls=IsDlgButtonChecked(w,127)==BST_CHECKED;
            DWORD value=mirrorControls?1:0; RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"KeepControls",REG_DWORD,&value,sizeof(value)); return TRUE;
        }
        case 128:
            if(session && IsWindow(mirrorWindow) && !mirrorClosing){if(IsIconic(mirrorWindow)) ShowWindow(mirrorWindow,SW_RESTORE); SetForegroundWindow(mirrorWindow);} return TRUE;
        case 129:
            if(mirror_window_valid() && !mirrorClosing && PostMessageW(mirrorWindow,WM_CLOSE,0,0)){
                mirrorClosing=TRUE; mirrorCloseStarted=GetTickCount64(); mirrorCloseNotice=FALSE; enable_actions(w,FALSE); EnableWindow(GetDlgItem(w,128),FALSE); EnableWindow(GetDlgItem(w,129),FALSE);
                status(w,mirrorRecord?tr(L"Finalizing MP4. Please keep Tetherlume open.",L"MP4 wird abgeschlossen. Tetherlume geöffnet lassen."):tr(L"Closing session safely…",L"Verbindung wird sicher beendet…"));
            } return TRUE;
        case 145: {
            if(!session){
                forwardAudio=IsDlgButtonChecked(w,145)==BST_CHECKED;
                DWORD value=forwardAudio?1:0;
                RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"ForwardAudio",REG_DWORD,&value,sizeof(value));
            }
            return TRUE;
        }
        case 144: {
            if(HIWORD(wp)==CBN_SELCHANGE && !session){
                LRESULT sel=SendDlgItemMessageW(w,144,CB_GETCURSEL,0,0);
                if(sel>=0 && sel<=3){videoProfile=(int)sel;DWORD value=(DWORD)sel;RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"VideoProfile",REG_DWORD,&value,sizeof(value));}
            }
            return TRUE;
        }
        case 126: {
            if(HIWORD(wp)==CBN_SELCHANGE){LRESULT sel=SendDlgItemMessageW(w,126,CB_GETCURSEL,0,0);if(sel>=0 && sel<=4){mirrorMode=(int)sel;DWORD value=(DWORD)sel;RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"MirrorMode",REG_DWORD,&value,sizeof(value));}}
            return TRUE;
        }
        case 101: {
            DWORD value=IsDlgButtonChecked(w,101)==BST_CHECKED;
            RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"ScreenOff",REG_DWORD,&value,sizeof(value)); return TRUE;
        }
        case 124: test_wifi(w); return TRUE;
        case 122: paste_wifi(w); return TRUE;
        case 123: ShellExecuteW(w,L"open",L"https://marcelmolitor.github.io/tetherlume/web/#wifi",NULL,NULL,SW_SHOWNORMAL); return TRUE;
        case 119: open_wifi(w); return TRUE;
        case 148: launch_wifi_native(w); return TRUE;
        case 120: ShellExecuteW(w,L"open",L"https://github.com/MarcelMolitor/MarcelMolitor.github.io/releases/download/tetherlume-android-latest/Tetherlume.apk",NULL,NULL,SW_SHOWNORMAL); return TRUE;
        case 142: {
            BOOL desired=IsDlgButtonChecked(w,142)==BST_CHECKED;
            if(desired && !trayAdded)trayAdded=tray_icon(w,NIM_ADD);
            trayEnabled=desired && trayAdded;
            if(!desired && trayAdded){tray_icon(w,NIM_DELETE);trayAdded=FALSE;}
            DWORD value=trayEnabled?1:0;
            RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"MinimizeToTray",REG_DWORD,&value,sizeof(value));
            CheckDlgButton(w,142,trayEnabled?BST_CHECKED:BST_UNCHECKED);
            if(desired && !trayEnabled)MessageBoxW(w,tr(L"Notification icon unavailable.",L"Infobereichssymbol nicht verfügbar."),L"Tetherlume",MB_OK|MB_ICONWARNING);
            return TRUE;
        }
        case 141: {
            BOOL desired=IsDlgButtonChecked(w,141)==BST_CHECKED;
            BOOL ok=set_startup(desired);
            CheckDlgButton(w,141,startup_enabled()?BST_CHECKED:BST_UNCHECKED);
            if(!ok) MessageBoxW(w,tr(L"Windows startup preference could not be saved.",L"Windows-Autostart konnte nicht gespeichert werden."),L"Tetherlume",MB_OK|MB_ICONWARNING);
            return TRUE;
        }
        case 140: {
            usbAuto=IsDlgButtonChecked(w,140)==BST_CHECKED;
            DWORD value=usbAuto?1:0; RegSetKeyValueW(HKEY_CURRENT_USER,settings,L"UsbAutoOpen",REG_DWORD,&value,sizeof(value));
            if(usbCheck)usbCheckStale=TRUE;
            usbAttempted=session!=NULL;usbAbsentSamples=0;lastUsbState=-1;
            return TRUE;
        }
        case 102: case 103: launch(w,LOWORD(wp)==103); if(session){usbAttempted=TRUE;usbAbsentSamples=0;} return TRUE;
        case 104: ShellExecuteW(w,L"open",tr(L"https://marcelmolitor.github.io/android-desk/?lang=en",L"https://marcelmolitor.github.io/android-desk/de.html?lang=de"),NULL,NULL,SW_SHOWNORMAL); return TRUE;
        case IDCANCEL: if(fullView)toggle_dashboard(w);else SendMessageW(w,WM_CLOSE,0,0); return TRUE;
        }
    }
    if(msg==WM_TIMER && wp==3){poll_usb(w);return TRUE;}
    if(msg==WM_TIMER && wp==2){
        if(actionProcess && WaitForSingleObject(actionProcess,0)==WAIT_TIMEOUT && GetTickCount64()-actionStarted>=actionTimeoutMs){
            /* Stop only our short-lived ADB client, never the mirror or ADB server. */
            if(TerminateProcess(actionProcess,1460)){
                status(w,tr(L"Android command timed out. Check USB connection.",L"Android-Befehl hat das Zeitlimit erreicht. USB-Verbindung prüfen."));
            }
        }
        if(actionProcess && WaitForSingleObject(actionProcess,0)==WAIT_OBJECT_0){
            DWORD code=1;GetExitCodeProcess(actionProcess,&code);CloseHandle(actionProcess);actionProcess=NULL;KillTimer(w,2);
            enable_actions(w,session && mirrorArranged && !mirrorClosing && IsWindow(mirrorWindow));
            if(code) MessageBoxW(w,code==1460?tr(L"Android command timed out after 10 seconds. Check USB connection and authorization.",L"Android-Befehl nach 10 Sekunden abgebrochen. USB-Verbindung und Freigabe prüfen."):tr(L"Android command failed. Check USB connection and authorization.",L"Android-Befehl fehlgeschlagen. USB-Verbindung und Freigabe prüfen."),L"Tetherlume",MB_OK|MB_ICONWARNING);
        }return TRUE;
    }
    if (msg==WM_TIMER && wp==1 && session && WaitForSingleObject(session,0)==WAIT_TIMEOUT) {
        if(mirrorClosing && !mirrorCloseNotice && GetTickCount64()-mirrorCloseStarted>=15000){
            mirrorCloseNotice=TRUE;
            status(w,mirrorRecord?tr(L"Recording finalization is taking longer. Do not force-close scrcpy; the MP4 could be damaged.",L"Aufnahmeabschluss dauert länger. scrcpy nicht zwangsweise beenden; die MP4-Datei könnte beschädigt werden."):tr(L"Session is still closing. The process has not exited yet.",L"Sitzung wird noch beendet. Der Prozess läuft weiterhin."));
        }
        arrange_mirror(w);
        BOOL ready=mirrorArranged && !mirrorClosing && mirror_window_valid();
        if(!actionProcess)enable_actions(w,ready);
        EnableWindow(GetDlgItem(w,128),ready);EnableWindow(GetDlgItem(w,129),ready);
        if(ready && !mirrorReadyAnnounced){
            mirrorReadyAnnounced=TRUE;
            status(w,mirrorRecord?tr(L"Recording active. Close the device window to save MP4.",L"Aufnahme aktiv. Gerätefenster schließen, um MP4 zu speichern."):tr(L"Device screen connected. Alt+W fits the window; Alt+F toggles fullscreen.",L"Gerätebildschirm verbunden. Alt+W passt das Fenster an; Alt+F wechselt Vollbild."));
        }
        if(!ready && !mirrorClosing)mirrorReadyAnnounced=FALSE;
        return TRUE;
    }
    if (msg==WM_TIMER && wp==1 && session && WaitForSingleObject(session,0)==WAIT_OBJECT_0) {
        DWORD code=1; BOOL exitKnown=GetExitCodeProcess(session,&code); BOOL wasWifi=nativeWifiSession, wasRecording=mirrorRecord; CloseHandle(session); session=NULL; mirrorRecord=FALSE;
        KillTimer(w,1); desktopDocked=FALSE; ShowWindow(GetDlgItem(w,133),SW_SHOW); mirrorClosing=FALSE; EnableWindow(GetDlgItem(w,127),TRUE); EnableWindow(GetDlgItem(w,128),FALSE); EnableWindow(GetDlgItem(w,129),FALSE); mirrorWindow=NULL; if(mirrorArranged && IsIconic(w)) ShowWindow(w,SW_RESTORE); mirrorArranged=FALSE; nativeWifiSession=FALSE; sessionEndpoint[0]=0; EnableWindow(GetDlgItem(w,148),TRUE); EnableWindow(GetDlgItem(w,147),TRUE); EnableWindow(GetDlgItem(w,145),TRUE); EnableWindow(GetDlgItem(w,144),TRUE); EnableWindow(GetDlgItem(w,126),TRUE); EnableWindow(GetDlgItem(w,110),TRUE); EnableWindow(GetDlgItem(w,111),TRUE); refresh(w);
        if (!exitKnown) {
            status(w,tr(L"Session ended; exit status unavailable. Check any recording before reuse.",L"Sitzung beendet; Exitstatus unbekannt. Aufnahme bei Bedarf prüfen."));
        } else if (code) {
            wchar_t detail[768];
            const wchar_t *hint=wasWifi ?
                tr(L"Check wireless debugging, pairing and the current connection port.",L"WLAN-Debugging, Kopplung und aktuellen Verbindungsport prüfen.") :
                tr(L"Unlock the phone, approve USB debugging and check the data cable.",L"Handy entsperren, USB-Debugging bestätigen und Datenkabel prüfen.");
            StringCchPrintfW(detail,ARRAYSIZE(detail),tr(L"Connection ended (exit code %lu). %ls",L"Verbindung beendet (Fehlercode %lu). %ls"),(unsigned long)code,hint);
            status(w,detail);
        } else if(wasRecording) {
            status(w,tr(L"Recording session ended. Check the MP4 file in the selected folder.",L"Aufnahmesitzung beendet. MP4-Datei im gewählten Ordner prüfen."));
        } else status(w,tr(L"Session ended.",L"Sitzung beendet."));
        return TRUE;
    }
    if(msg==WM_WIFI_RESULT){
        if(wifiProbe){CloseHandle(wifiProbe);wifiProbe=NULL;}
        EnableWindow(GetDlgItem(w,124),TRUE);
        status(w,wp==200?tr(L"Local HTTP session responded. Open Wi-Fi screen to view.",L"Lokale HTTP-Sitzung antwortet. WLAN-Bildschirm öffnen.") : wp==403?tr(L"Session rejected. Copy a fresh link from the app.",L"Sitzung abgelehnt. Neuen Link aus der App kopieren.") : tr(L"No usable response. Check Wi-Fi, sharing and session link.",L"Keine nutzbare Antwort. WLAN, Freigabe und Sitzungslink prüfen."));return TRUE;
    }
    if (msg==WM_CLOSE) {
        if(actionProcess){status(w,tr(L"Android command still running.",L"Android-Befehl läuft noch."));return TRUE;}
        if(wifiProbe){status(w,tr(L"Connection test is still running.",L"Verbindungstest läuft noch."));return TRUE;}
        if (session) { MessageBoxW(w,tr(L"Close the mirrored device window first to save any active recording.",L"Schließe zuerst das gespiegelte Gerätefenster, damit die Aufnahme gespeichert wird."),L"Tetherlume",MB_OK); return TRUE; }
        if(trayAdded){tray_icon(w,NIM_DELETE);trayAdded=FALSE;}
        KillTimer(w,3); if(usbCheck){TerminateProcess(usbCheck,1460);CloseHandle(usbCheck);usbCheck=NULL;} if(usbOutput){CloseHandle(usbOutput);usbOutput=NULL;}
        EndDialog(w,0); return TRUE;
    }
    return FALSE;
}
static BOOL CALLBACK activate_existing(HWND w,LPARAM unused){
    (void)unused;
    if(!GetPropW(w,instanceProperty))return TRUE;
    if(activateMessage)PostMessageW(w,activateMessage,0,0);
    return FALSE;
}
int WINAPI wWinMain(HINSTANCE instance,HINSTANCE prev,PWSTR args,int show) {
    (void)prev;(void)show; SetProcessDPIAware();
    if(args && wcscmp(args,L"--self-test-usb")==0)return usb_self_test();
    backgroundStart=args && wcscmp(args,L"--background")==0;
    activateMessage=RegisterWindowMessageW(L"TetherlumeDesktop.Activate.1");
    HANDLE guard=CreateMutexW(NULL,FALSE,L"Local\\TetherlumeDesktop.Instance.1");
    DWORD error=GetLastError();
    if(!guard)return 1;
    if(error==ERROR_ALREADY_EXISTS){
        if(!backgroundStart)EnumWindows(activate_existing,0);
        CloseHandle(guard);return 0;
    }
    int result=DialogBoxParamW(instance,MAKEINTRESOURCEW(100),NULL,dialog,0)==-1?1:0;
    CloseHandle(guard);return result;
}
