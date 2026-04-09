# Jisung Jung - Personal Homepage

Personal landing page for Jisung Jung, Data Scientist & ML Engineer.

## Local Development

```bash
# Python
python -m http.server 3456

# Then open http://localhost:3456
```

## Deployment

### Option 1: GitHub Pages
1. Create a GitHub repo (e.g., `username.github.io` or any repo name)
2. Push this folder to the repo
3. Go to Settings > Pages > Source: Deploy from branch (main)
4. Your site will be live at `https://username.github.io/`

### Option 2: Azure Static Web Apps
1. Install Azure CLI: `az login`
2. Create a Static Web App:
   ```bash
   az staticwebapp create \
     --name jisung-jung-homepage \
     --resource-group <your-rg> \
     --source . \
     --branch main \
     --app-location "/" \
     --output-location "/"
   ```
3. Or deploy via Azure Portal > Static Web Apps > Create

## Customization

- **Profile Photo**: Replace the placeholder `<img>` src in `index.html` with your actual photo (recommended: 220x280px)
- **Content**: Edit sections in `index.html`
- **Colors**: Modify `style.css` (main variables at the top)
- **Resume**: Add a `resume.pdf` file and update the Resume nav link href
