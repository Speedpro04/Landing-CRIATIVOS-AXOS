# Landing criativos.axoshub.com

Site estático (HTML, CSS e JS dentro do `index.html`), servido por nginx. Sem build e sem Node.

## Deploy no EasyPanel
1. **Create > App**, nome `criativos` (ou o que preferir).
2. **Source > GitHub**: repositório `Speedpro04/Landing-CRIATIVOS-AXOS`, branch `main`, caminho de build `/`.
3. **Build**: tipo **Dockerfile**, arquivo `Dockerfile`.
4. **Domains & Proxy**: domínio `criativos.axoshub.com`, **porta 80**, HTTPS ligado (certificado automático).
5. **Deploy**.
6. No DNS de `axoshub.com`, crie o registro `criativos` (tipo A) apontando para o IP do servidor do EasyPanel.

Não há variáveis de ambiente nem volumes. Verificação de saúde: `GET /healthz` responde `ok`.

## O que está na imagem
`index.html`, `privacidade.html`, `termos.html`, `404.html`, `robots.txt`, `sitemap.xml` e a pasta `assets/` (vídeos de exemplo, pôsteres, artes, logo e favicon, cerca de 10 MB).
`nginx.conf` aplica gzip, cabeçalhos de segurança (incluindo Content-Security-Policy), HTML sempre revalidado e cache de 7 dias para `assets/`.

## Como as páginas são geradas
`construir-lp.py` monta as páginas e `textos_legais.py` guarda os textos da política e dos termos. Eles leem arquivos do estúdio (artes na raiz da pasta CRIATIVOS-AXOS), por isso só rodam lá: `python -B construir-lp.py`. Neste repositório entra o resultado já gerado.

- Preço: a variável `PRECO` em `construir-lp.py` está vazia de propósito. Preenchida, o valor aparece no pacote.
- Os campos entre colchetes em `textos_legais.py` (e-mail de privacidade, encarregado, hospedagem, prazos, foro) precisam ser preenchidos antes de publicar.
- Imagens de exemplo são ilustrativas e a narração é de IA, e a página avisa isso.
