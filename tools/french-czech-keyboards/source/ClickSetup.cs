using System;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Threading.Tasks;
using System.Windows.Forms;
[assembly: AssemblyTitle("FCY a FCZ – instalátor")]
[assembly: AssemblyProduct("French Czech Keyboards")]
[assembly: AssemblyCompany("Martin Bartovský")]
[assembly: AssemblyVersion("1.1.2.0")]
class ClickSetup : Form {
    ComboBox choice = new ComboBox();
    Button install = new Button(), remove = new Button();
    Label status = new Label();
    bool busy;
    static string Extract() {
        string dir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "FrenchCzechKeyboards", "Setup", Guid.NewGuid().ToString("N"));
        Directory.CreateDirectory(dir);
        string zip = Path.Combine(dir, "package.zip");
        using (Stream input = Assembly.GetExecutingAssembly().GetManifestResourceStream("package.zip"))
        using (Stream output = File.Create(zip)) input.CopyTo(output);
        ZipFile.ExtractToDirectory(zip, dir);
        File.Delete(zip);
        return Path.Combine(dir, "French-Czech-Keyboards");
    }
    static int Run(string dir, string args) {
        var start = new ProcessStartInfo(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.System), @"WindowsPowerShell\v1.0\powershell.exe"));
        start.Arguments = "-NoProfile -ExecutionPolicy Bypass -File \"" + Path.Combine(dir, "Setup.ps1") + "\" " + args;
        start.UseShellExecute = false; start.CreateNoWindow = true;
        // Windows PowerShell must load its own built-in modules, even when
        // launched by PowerShell 7 or another host with a custom module path.
        start.EnvironmentVariables.Remove("PSModulePath");
        start.RedirectStandardOutput = true; start.RedirectStandardError = true;
        using (var p = Process.Start(start)) {
            var stdout = p.StandardOutput.ReadToEndAsync(); var stderr = p.StandardError.ReadToEndAsync();
            p.WaitForExit(); Task.WaitAll(stdout, stderr);
            File.WriteAllText(Path.Combine(dir, "installation.log"), stdout.Result + Environment.NewLine + stderr.Result);
            return p.ExitCode;
        }
    }
    ClickSetup() {
        Text = "FCY a FCZ – instalace klávesnic";
        ClientSize = new Size(580, 420); StartPosition = FormStartPosition.CenterScreen;
        FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false;
        Font = new Font("Segoe UI", 10);
        BackColor = Color.FromArgb(248,250,252); ForeColor = Color.FromArgb(30,41,59);
        var accent = new Panel { BackColor=Color.FromArgb(37,99,235), Dock=DockStyle.Top, Height=5 };
        var brand = new Label { Text="FCY / FCZ   •   FRENCH CZECH KEYBOARDS", Location=new Point(28,24), Size=new Size(524,22), ForeColor=Color.FromArgb(37,99,235), Font=new Font("Segoe UI",9,FontStyle.Bold) };
        var title = new Label { Text = "Francouzština na české klávesnici", Location = new Point(28,56), Size = new Size(524,36), Font = new Font("Segoe UI",18,FontStyle.Bold) };
        var detail = new Label { Text = "Vyberte rozložení. Vaše původní klávesnice zůstanou dostupné.\nWindows požádá o oprávnění správce.", Location = new Point(28,108), Size = new Size(524,48), ForeColor=Color.FromArgb(71,85,105) };
        choice.SetBounds(28,172,524,30); choice.DropDownStyle = ComboBoxStyle.DropDownList;
        choice.Items.AddRange(new object[]{"Obě varianty – FCY + FCZ", "FCY – French Czech QWERTY", "FCZ – French Czech QWERTZ"}); choice.SelectedIndex = 0;
        install.Text = "Nainstalovat"; install.SetBounds(28,222,252,44);
        remove.Text = "Odinstalovat"; remove.SetBounds(300,222,252,44);
        StyleButton(install,Color.FromArgb(21,128,61),Color.FromArgb(22,101,52));
        StyleButton(remove,Color.FromArgb(185,28,28),Color.FromArgb(153,27,27));
        status.SetBounds(28,280,350,55); status.Text = "Verze 1.1.2 • Windows x64 / x86";
        status.ForeColor=Color.FromArgb(71,85,105); status.Font=new Font("Segoe UI",9);
        var line = new Panel {BackColor=Color.FromArgb(226,232,240), Location=new Point(28,342), Size=new Size(524,1)};
        var author = new Label {Text="Martin Bartovský", Location=new Point(28,360), Size=new Size(240,22), Font=new Font("Segoe UI",10,FontStyle.Bold)};
        var email = Contact("martin@bartovsky.com", "mailto:martin@bartovsky.com",28,386,270);
        var web = Contact("bartovsky.com", "https://bartovsky.com",400,386,152);
        var mapping = new Button {Text="Rozložení kláves", Location=new Point(390,280), Size=new Size(162,34), FlatStyle=FlatStyle.Flat, BackColor=Color.White, ForeColor=Color.FromArgb(37,99,235), Cursor=Cursors.Hand};
        mapping.FlatAppearance.BorderColor=Color.FromArgb(203,213,225);
        mapping.Click += (s,e) => ShowMapping();
        Controls.AddRange(new Control[]{accent,brand,title,detail,choice,install,remove,status,line,author,email,web,mapping});
        install.Click += async (s,e) => await Execute(false);
        remove.Click += async (s,e) => await Execute(true);
        FormClosing += (s,e) => {if(busy)e.Cancel=true;};
    }
    void ShowMapping() {
        using(var dialog=new Form()) {
            dialog.Text="FCY / FCZ – rozložení kláves";
            dialog.ClientSize=new Size(600,580); dialog.StartPosition=FormStartPosition.CenterParent;
            dialog.Font=new Font("Segoe UI",10); dialog.BackColor=BackColor;
            dialog.FormBorderStyle=FormBorderStyle.FixedDialog; dialog.MaximizeBox=false; dialog.MinimizeBox=false;
            var title=new Label {Text="Kde najdete francouzské znaky", Location=new Point(24,20), Size=new Size(552,32), Font=new Font("Segoe UI",16,FontStyle.Bold)};
            var intro=new Label {Text="FCY = QWERTY   •   FCZ = QWERTZ\nMapování je stejné, liší se poloha Y a Z.", Location=new Point(24,64), Size=new Size(552,46)};
            var table=new ListView {Location=new Point(24,122), Size=new Size(552,290), View=View.Details, FullRowSelect=true, GridLines=true, HeaderStyle=ColumnHeaderStyle.Nonclickable, MultiSelect=false};
            table.Columns.Add("Česká klávesa / zkratka",260); table.Columns.Add("Francouzský znak",250);
            string[] original={"ě","š","č","ř","ž","ý","á","í","é","ú","ů","AltGr + D","AltGr + I","AltGr + U","AltGr + O","AltGr + A","AltGr + Y","AltGr + E"};
            string[] mapped={"è","ê","ç","à","â","ô","ä","î","é","ù","û","ë","ï","ü","œ","æ","ÿ","€"};
            for(int i=0;i<original.Length;i++) table.Items.Add(new ListViewItem(new[]{original[i],mapped[i]}));
            var notes=new Label {Text="AltGr je pravý Alt. U zkratek se řiďte písmenem ve zvoleném rozložení.\n\nVelká písmena È Ê Ç…: zapněte Caps Lock.\nVelká písmena ze zkratek: AltGr + Shift + příslušné písmeno.\nShift na horní řadě zachovává číslice.", Location=new Point(24,428), Size=new Size(552,104), Font=new Font("Segoe UI",9)};
            var close=new Button {Text="Zavřít", Location=new Point(456,538), Size=new Size(120,30), DialogResult=DialogResult.OK};
            dialog.Controls.AddRange(new Control[]{title,intro,table,notes,close}); dialog.AcceptButton=close; dialog.CancelButton=close;
            dialog.ShowDialog(this);
        }
    }
    static void StyleButton(Button button, Color normal, Color hover) {
        button.FlatStyle=FlatStyle.Flat; button.FlatAppearance.BorderSize=0;
        button.UseVisualStyleBackColor=false; button.BackColor=normal; button.ForeColor=Color.White;
        button.FlatAppearance.MouseOverBackColor=hover; button.FlatAppearance.MouseDownBackColor=hover;
        button.Font=new Font("Segoe UI",11,FontStyle.Bold); button.Cursor=Cursors.Hand;
    }
    LinkLabel Contact(string text,string url,int x,int y,int width) {
        var link=new LinkLabel {Text=text, Location=new Point(x,y), Size=new Size(width,22), LinkColor=Color.FromArgb(37,99,235), ActiveLinkColor=Color.FromArgb(30,64,175), LinkBehavior=LinkBehavior.HoverUnderline};
        link.LinkClicked += (s,e) => {try {Process.Start(new ProcessStartInfo(url){UseShellExecute=true});} catch {MessageBox.Show(this,"Odkaz se nepodařilo otevřít: "+url);}};
        return link;
    }
    async Task Execute(bool uninstall) {
        if (uninstall && MessageBox.Show(this,"Přepněte na původní klávesnici. Odebrat vybrané rozložení?", "Odebrání klávesnic",MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
        busy=true; install.Enabled=remove.Enabled=choice.Enabled=false;
        string dir=null;
        try {
            string layout = new[]{"Both","FCY","FCZ"}[choice.SelectedIndex];
            status.Text="Probíhá příprava. Potvrďte případnou výzvu Windows k oprávnění správce.";
            dir=await Task.Run(() => Extract());
            int result=await Task.Run(() => Run(dir,"-Action "+(uninstall?"Uninstall":"Install")+" -Layout "+layout));
            if(result!=0) throw new Exception("Instalátor změnu nedokončil. Podrobnosti jsou v souboru installation.log.");
            status.Text=uninstall?"Odebrání dokončeno. Je-li některý soubor používán, restartujte Windows a odebrání zopakujte.":"Hotovo. Klávesnice vyberete pomocí Win + mezerník. Pokud chybí, odhlaste se a přihlaste.";
        } catch(Exception ex) {
            status.Text="Změna nebyla dokončena.";
            MessageBox.Show(this,ex.Message+(dir==null?"":"\n\n"+dir),"Instalace",MessageBoxButtons.OK,MessageBoxIcon.Error);
        } finally {busy=false; install.Enabled=remove.Enabled=choice.Enabled=true;}
    }
    [STAThread] static int Main(string[] args) {
        if(args.Length==1 && args[0]=="--check") {
            try {return Run(Extract(),"-Check");} catch {return 1;}
        }
        Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
        Application.Run(new ClickSetup()); return 0;
    }
}
