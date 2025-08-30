from flask import Flask, render_template, request
import dns.resolver

app = Flask(__name__)

def check_spf(domain):
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        for rdata in answers:
            if 'v=spf1' in str(rdata):
                return "✅ SPF record found"
        return "❌ No SPF record"
    except:
        return "❌ No SPF record"

def check_dmarc(domain):
    try:
        dmarc_domain = "_dmarc." + domain
        answers = dns.resolver.resolve(dmarc_domain, 'TXT')
        for rdata in answers:
            if 'v=DMARC1' in str(rdata):
                return "✅ DMARC record found"
        return "❌ No DMARC record"
    except:
        return "❌ No DMARC record"

def check_dkim(domain):
    # Common DKIM selectors used by major providers
    common_selectors = ["default", "google", "selector1", "selector2", "20210112", "mail", "s1", "s2"]

    for selector in common_selectors:
        try:
            dkim_domain = selector + "._domainkey." + domain
            answers = dns.resolver.resolve(dkim_domain, 'TXT')
            for rdata in answers:
                if 'v=DKIM1' in str(rdata):
                    return f"✅ DKIM record found (selector: {selector})"
        except:
            continue
    return "❌ No DKIM record found with common selectors"


@app.route("/", methods=["GET", "POST"])
def home():
    result = {}
    if request.method == "POST":
        domain = request.form["domain"]
        result["domain"] = domain
        result["spf"] = check_spf(domain)
        result["dkim"] = check_dkim(domain)
        result["dmarc"] = check_dmarc(domain)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
