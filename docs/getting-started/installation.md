# Installation

<div class="lang-en">

## Requirements

- Python **3.8+**
- pip 21+

SeraPlot ships as a compiled Rust extension (`.pyd` / `.so`) bundled in the wheel. There is **no compiler required** on the user side — the binary is pre-built for each platform.

---
## Install

<div class="sp-inst-sw">
<div class="sp-inst-tabs">
<button class="sp-inst-tab on" onclick="spInst('en','pip',this)">📦 pip</button>
<button class="sp-inst-tab" onclick="spInst('en','uv',this)">⚡ uv</button>
<button class="sp-inst-tab" onclick="spInst('en','conda',this)">🐍 conda</button>
<button class="sp-inst-tab" onclick="spInst('en','npm',this)">📦 npm</button>
<button class="sp-inst-tab" onclick="spInst('en','nuget',this)">🧩 NuGet</button>
<button class="sp-inst-tab" onclick="spInst('en','maven',this)">☕ Maven</button>
</div>
<div class="sp-inst-body">

<div id="sp-inst-en-pip" class="sp-inst-pane on">
<p class="sp-inst-desc">Standard Python package installer — works in any environment:</p>
<div class="sp-inst-cmds">
<pre><code class="language-bash">pip install seraplot</code></pre>
<pre><code class="language-bash">pip install seraplot</code></pre>
<pre><code class="language-bash">pip install --upgrade seraplot</code></pre>
</div>
<div class="sp-inst-note"><span>💡</span><span>For project isolation, always install inside a virtual environment: <code>python -m venv .venv && .venv\Scripts\activate</code></span></div>
</div>

<div id="sp-inst-en-uv" class="sp-inst-pane">
<div class="sp-inst-tag">⚡ Recommended — 10–100× faster than pip</div>
<p class="sp-inst-desc"><a href="https://github.com/astral-sh/uv" target="_blank" rel="noopener">uv</a> is a next-generation Python package manager written in Rust — resolves and installs packages in milliseconds.</p>
<pre><code class="language-bash">uv add seraplot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Run <code>pip install uv</code> once to install uv, then use <code>uv add</code> in any project.</span></div>
</div>

<div id="sp-inst-en-conda" class="sp-inst-pane">
<p class="sp-inst-desc">Install from the conda-forge channel, or declare it in your environment file:</p>
<pre><code class="language-bash">conda install -c conda-forge seraplot</code></pre>
<p class="sp-inst-desc" style="margin-top:12px">Or add to <code>environment.yml</code>:</p>
<pre><code class="language-yaml">dependencies:
  - pip:
    - seraplot</code></pre>
</div>

<div id="sp-inst-en-npm" class="sp-inst-pane">
<p class="sp-inst-desc">The Rust core compiled to WebAssembly, called directly — no server, no bridge:</p>
<pre><code class="language-bash">npm install seraplot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Supports Node.js 18, 20, 22 and 24.</span></div>
</div>

<div id="sp-inst-en-nuget" class="sp-inst-pane">
<p class="sp-inst-desc">P/Invoke bindings over the same compiled Rust library:</p>
<pre><code class="language-bash">dotnet add package SeraPlot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Targets .NET Framework 4.8, and .NET 6.0 through 10.0.</span></div>
</div>

<div id="sp-inst-en-maven" class="sp-inst-pane">
<p class="sp-inst-desc">JNA bindings over the same compiled Rust library:</p>
<pre><code class="language-xml">&lt;dependency&gt;
  &lt;groupId&gt;io.github.feur25&lt;/groupId&gt;
  &lt;artifactId&gt;seraplot&lt;/artifactId&gt;
  &lt;version&gt;2.8.9&lt;/version&gt;
&lt;/dependency&gt;</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Supports Java 8 and newer.</span></div>
</div>

</div>
</div>

---

## Why the install is this simple

SeraPlot has **zero required Python dependencies**. The Rust extension is entirely self-contained — the HTML output embeds its own JavaScript inline and does not load anything from a CDN.

<div class="sp-why-card">
<div class="sp-why-item">
<strong>🌐 Works offline</strong>
<span>Charts render in air-gapped environments, emails, PDF exports via browser print — no CDN, no internet.</span>
</div>
<div class="sp-why-item">
<strong>🔒 No conflicts</strong>
<span>Zero dependency on <code>numpy</code>, <code>pandas</code>, or <code>scipy</code> — nothing to conflict with your existing stack.</span>
</div>
<div class="sp-why-item">
<strong>🚀 All platforms</strong>
<span>Pre-built wheels for Windows, Linux, and macOS. No compiler, no Rust toolchain needed.</span>
</div>
<div class="sp-why-item">
<strong>🪶 Tiny footprint</strong>
<span><code>pip install plotly</code> downloads ~15 MB. <code>pip install seraplot</code> downloads ~2 MB.</span>
</div>
</div>

</div>
<div class="lang-fr">

## Prérequis

- Python **3.8+**
- pip 21+

SeraPlot se distribue sous forme d'extension Rust compilée (`.pyd` / `.so`) incluse dans le wheel. **Aucun compilateur n'est requis** côté utilisateur — le binaire est pré-compilé pour chaque plateforme.

---
## Installer

<div class="sp-inst-sw">
<div class="sp-inst-tabs">
<button class="sp-inst-tab on" onclick="spInst('fr','pip',this)">📦 pip</button>
<button class="sp-inst-tab" onclick="spInst('fr','uv',this)">⚡ uv</button>
<button class="sp-inst-tab" onclick="spInst('fr','conda',this)">🐍 conda</button>
<button class="sp-inst-tab" onclick="spInst('fr','npm',this)">📦 npm</button>
<button class="sp-inst-tab" onclick="spInst('fr','nuget',this)">🧩 NuGet</button>
<button class="sp-inst-tab" onclick="spInst('fr','maven',this)">☕ Maven</button>
</div>
<div class="sp-inst-body">

<div id="sp-inst-fr-pip" class="sp-inst-pane on">
<p class="sp-inst-desc">Gestionnaire de paquets Python standard — fonctionne dans tous les environnements :</p>
<div class="sp-inst-cmds">
<pre><code class="language-bash">pip install seraplot</code></pre>
<pre><code class="language-bash">pip install seraplot</code></pre>
<pre><code class="language-bash">pip install --upgrade seraplot</code></pre>
</div>
<div class="sp-inst-note"><span>💡</span><span>Pour isoler votre projet, installez toujours dans un environnement virtuel : <code>python -m venv .venv && .venv\Scripts\activate</code></span></div>
</div>

<div id="sp-inst-fr-uv" class="sp-inst-pane">
<div class="sp-inst-tag">⚡ Recommandé — 10 à 100× plus rapide que pip</div>
<p class="sp-inst-desc"><a href="https://github.com/astral-sh/uv" target="_blank" rel="noopener">uv</a> est un gestionnaire de paquets Python nouvelle génération écrit en Rust — résout et installe les paquets en quelques millisecondes.</p>
<pre><code class="language-bash">uv add seraplot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Exécutez <code>pip install uv</code> une seule fois pour installer uv, puis utilisez <code>uv add</code> dans chaque projet.</span></div>
</div>

<div id="sp-inst-fr-conda" class="sp-inst-pane">
<p class="sp-inst-desc">Installez depuis le canal conda-forge, ou déclarez-le dans votre fichier d'environnement :</p>
<pre><code class="language-bash">conda install -c conda-forge seraplot</code></pre>
<p class="sp-inst-desc" style="margin-top:12px">Ou ajoutez dans <code>environment.yml</code> :</p>
<pre><code class="language-yaml">dependencies:
  - pip:
    - seraplot</code></pre>
</div>

<div id="sp-inst-fr-npm" class="sp-inst-pane">
<p class="sp-inst-desc">Le cœur Rust compilé en WebAssembly, appelé directement — pas de serveur, pas de pont :</p>
<pre><code class="language-bash">npm install seraplot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Compatible Node.js 18, 20, 22 et 24.</span></div>
</div>

<div id="sp-inst-fr-nuget" class="sp-inst-pane">
<p class="sp-inst-desc">Liaisons P/Invoke vers la même bibliothèque Rust compilée :</p>
<pre><code class="language-bash">dotnet add package SeraPlot</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Compatible .NET Framework 4.8, et .NET 6.0 à 10.0.</span></div>
</div>

<div id="sp-inst-fr-maven" class="sp-inst-pane">
<p class="sp-inst-desc">Liaisons JNA vers la même bibliothèque Rust compilée :</p>
<pre><code class="language-xml">&lt;dependency&gt;
  &lt;groupId&gt;io.github.feur25&lt;/groupId&gt;
  &lt;artifactId&gt;seraplot&lt;/artifactId&gt;
  &lt;version&gt;2.8.9&lt;/version&gt;
&lt;/dependency&gt;</code></pre>
<div class="sp-inst-note"><span>💡</span><span>Compatible Java 8 et plus récent.</span></div>
</div>

</div>
</div>

---

## Pourquoi l'installation est aussi simple

SeraPlot n'a **aucune dépendance Python requise**. L'extension Rust est entièrement autonome — le HTML embarque son propre JavaScript sans rien charger depuis un CDN.

<div class="sp-why-card">
<div class="sp-why-item">
<strong>🌐 Fonctionne hors ligne</strong>
<span>Les graphiques se génèrent en environnement isolé, dans les e-mails, en impression PDF — sans CDN ni internet.</span>
</div>
<div class="sp-why-item">
<strong>🔒 Zéro conflit</strong>
<span>Aucune dépendance sur <code>numpy</code>, <code>pandas</code> ou <code>scipy</code> — rien qui puisse entrer en conflit avec votre stack.</span>
</div>
<div class="sp-why-item">
<strong>🚀 Toutes plateformes</strong>
<span>Wheels pré-compilés pour Windows, Linux et macOS. Aucun compilateur, aucune toolchain Rust requise.</span>
</div>
<div class="sp-why-item">
<strong>🪶 Empreinte minimale</strong>
<span><code>pip install plotly</code> télécharge ~15 Mo. <code>pip install seraplot</code> télécharge ~2 Mo.</span>
</div>
</div>

</div>

<script>
function spInst(lang, pane, btn) {
  var wrap = btn.closest('.sp-inst-sw');
  wrap.querySelectorAll('.sp-inst-pane').forEach(function(p) { p.classList.remove('on'); });
  wrap.querySelectorAll('.sp-inst-tab').forEach(function(b) { b.classList.remove('on'); });
  document.getElementById('sp-inst-' + lang + '-' + pane).classList.add('on');
  btn.classList.add('on');
}
</script>

</div>
