// All account data and actions on this recording page are fictitious.
const ic = (name) =>
  '<i class="ic" style="--i:url(assets/icons/' + name + '.svg)"></i>';
const LOGO =
  '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="8" fill="#ffc72c"/><path d="M20 6.5l11.5 4.2v9.1c0 7.3-4.8 12-11.5 13.9C13.3 31.8 8.5 27.1 8.5 19.8v-9.1z" fill="#0b4ea2"/><path d="M14.6 25.2L20 12.6l5.4 12.6L20 22z" fill="#ffc72c"/></svg>';
const months = [
  { name: "October", short: "Oct", days: 31, opening: "2,956.81", incoming: "3,700.00", outgoing: "3,408.31", closing: "3,248.50" },
  { name: "September", short: "Sep", days: 30, opening: "2,713.94", incoming: "3,700.00", outgoing: "3,457.13", closing: "2,956.81" },
  { name: "August", short: "Aug", days: 31, opening: "2,580.62", incoming: "3,700.00", outgoing: "3,566.68", closing: "2,713.94" },
];
let content;
function bankShell() {
  document.body.className = "bank";
  document.body.innerHTML =
    '<div class="utility"><b>Personal</b><span>Business</span><span>Wealth</span><span class="spacer">Locations</span><span>Contact us</span><span>Français</span></div>' +
    '<header class="masthead"><div class="logo">' +
    LOGO +
    '<div class="logo-word">Northline<small>BANK</small></div></div><nav class="tabs" id="tabs"></nav><div class="who"><button class="bell" id="notifications" aria-label="Notifications">' +
    ic("bell") +
    '</button><span>Maya Bennett</span><button class="signout" id="signout">Sign out</button></div></header><main id="content"></main>';
  content = document.getElementById("content");
  document.getElementById("notifications").onclick = () =>
    bankDialog("Notifications", "Your October statement is ready to view.");
  document.getElementById("signout").onclick = () =>
    bankDialog("Sign out", "This sample page keeps you signed in for the recording.");
}
function bankNav(selected) {
  const items = [
    ["accounts", "Accounts", bankOverview],
    ["transfers", "Pay & Transfer", bankTransfers],
    ["statements", "Statements", bankStatements],
    ["investments", "Investments", () => bankDialog("Investments", "Investing is not part of this sample account.")],
    ["help", "Help", () => bankDialog("Help", "This sample page supports statement downloads and local navigation. It does not connect to a bank.")],
  ];
  const tabs = document.getElementById("tabs");
  tabs.innerHTML = items
    .map(
      ([id, label]) =>
        '<button id="' + id + '"' + (selected === id ? ' class="active" aria-current="page"' : "") + ">" + label + "</button>",
    )
    .join("");
  for (const [id, , fn] of items) document.getElementById(id).onclick = fn;
}
const foot = '<p class="foot">' + ic("shield") + "Sample account with fictitious data. Your session is secure.</p>";
function bankStart() {
  bankShell();
  bankOverview();
}
function bankOverview() {
  document.title = "Accounts | Northline Bank";
  bankNav("accounts");
  content.innerHTML =
    '<div class="page-head"><h1>Good afternoon, Maya</h1><span class="stamp">Last signed in Nov 14, 2026 at 9:12 a.m.</span></div>' +
    '<div class="grid"><div>' +
    '<section class="card"><div class="card-head"><h2>Bank accounts</h2><span class="stamp">CAD</span></div><table><thead><tr><th>Account</th><th>Account number</th><th class="num">Balance</th></tr></thead><tbody>' +
    '<tr><td><div class="acct"><span class="acct-mark">' + ic("landmark") + '</span><div><div class="acct-name">Everyday Chequing</div><div class="acct-no">Day-to-day banking</div></div></div></td><td class="acct-no">04821-5532190</td><td class="num">$3,248.50</td></tr>' +
    '<tr><td><div class="acct"><span class="acct-mark">' + ic("trending-up") + '</span><div><div class="acct-name">High Interest eSavings</div><div class="acct-no">2.35% interest</div></div></div></td><td class="acct-no">04821-6119063</td><td class="num">$8,612.74</td></tr>' +
    '<tr class="total"><td colspan="2">Total</td><td class="num">$11,861.24</td></tr></tbody></table></section>' +
    '<section class="card"><div class="card-head"><h2>Credit cards</h2></div><table><thead><tr><th>Card</th><th>Available credit</th><th class="num">Balance</th></tr></thead><tbody>' +
    '<tr><td><div class="acct"><span class="acct-mark">' + ic("credit-card") + '</span><div><div class="acct-name">Northline Rewards Visa</div><div class="acct-no">•••• 4417</div></div></div></td><td class="acct-no">$9,587.82</td><td class="num">$412.18</td></tr></tbody></table></section>' +
    "</div><div>" +
    '<section class="card"><div class="card-head"><h2>Quick actions</h2></div><div class="actions">' +
    '<button class="action" id="send-money">' + ic("send") + "Send money" + ic("arrow-right") + "</button>" +
    '<button class="action" id="pay-bill">' + ic("receipt") + "Pay a bill" + ic("arrow-right") + "</button>" +
    '<button class="action" id="move-money">' + ic("refresh-cw") + "Move money between accounts" + ic("arrow-right") + "</button></div></section>" +
    '<section class="card"><div class="card-head"><h2>Recent activity</h2></div><ul class="activity">' +
    '<li><span>Payroll deposit<small>Nov 13</small></span><span class="pos">+$1,850.00</span></li>' +
    "<li><span>Green Grocer Market<small>Nov 12</small></span><span>−$64.27</span></li>" +
    "<li><span>City Transit Pass<small>Nov 10</small></span><span>−$110.00</span></li></ul></section>" +
    "</div></div>" +
    foot;
  for (const id of ["send-money", "pay-bill", "move-money"])
    document.getElementById(id).onclick = bankTransfers;
}
function bankStatements() {
  document.title = "Statements | Northline Bank";
  bankNav("statements");
  content.innerHTML =
    '<div class="page-head"><h1>Statements</h1><span class="stamp">Online statements for the last 7 years</span></div>' +
    '<section class="card"><div class="filters"><select aria-label="Account"><option>Everyday Chequing 04821-5532190</option></select><select aria-label="Year"><option>2026</option></select></div><table><thead><tr><th>Statement</th><th>Period</th><th class="num">Closing balance</th><th></th></tr></thead><tbody>' +
    months
      .map(
        (m, i) =>
          '<tr><td><div class="doc">' + ic("file-text") + '<span class="acct-name">' + m.name + " 2026</span></div></td><td class=\"acct-no\">" +
          m.short + " 1 to " + m.short + " " + m.days + ", 2026</td><td class=\"num\">$" + m.closing +
          '</td><td style="text-align:right"><button class="view" id="month-' + i + '" aria-label="View ' + m.name + ' statement">View' + ic("arrow-right") + "</button></td></tr>",
      )
      .join("") +
    "</tbody></table></section>" +
    foot;
  months.forEach((_, i) => (document.getElementById("month-" + i).onclick = () => bankDetail(i)));
}
function bankDetail(index) {
  const m = months[index];
  document.title = m.name + " 2026 statement | Northline Bank";
  bankNav("statements");
  content.innerHTML =
    '<div class="crumb"><button class="link" id="back-statements">Statements</button>' + ic("chevron-right") + "<span>" + m.name + " 2026</span></div>" +
    '<div class="page-head"><h1>' + m.name + ' 2026 statement</h1><span class="stamp">Everyday Chequing 04821-5532190</span></div>' +
    '<div class="grid"><section class="card preview" aria-label="Statement preview"><div class="paper"><div class="paper-top"><div class="logo">' + LOGO +
    '<div class="logo-word">Northline</div></div><span class="stamp">' + m.short + " 1 to " + m.short + " " + m.days + ", 2026</span></div><dl>" +
    "<dt>Opening balance</dt><dd>$" + m.opening + "</dd><dt>Deposits and credits</dt><dd>+$" + m.incoming + "</dd><dt>Withdrawals and debits</dt><dd>−$" + m.outgoing +
    "</dd><dt>Closing balance</dt><dd>$" + m.closing + "</dd></dl></div></section>" +
    '<section class="card details"><h2 style="margin-bottom:16px">Statement details</h2><dl><dt>Account</dt><dd>Chequing 4821</dd><dt>Format</dt><dd>PDF</dd><dt>Closing balance</dt><dd>$' +
    m.closing + '</dd></dl><button class="primary" id="download">' + ic("download") + 'Download PDF</button><div id="toast" class="success" role="status"></div></section></div>' +
    foot;
  document.getElementById("back-statements").onclick = bankStatements;
  document.getElementById("download").onclick = function () {
    const file = m.name + "-2026-statement.pdf";
    const a = document.createElement("a");
    a.href = "statements/" + file;
    a.download = file;
    a.click();
    this.innerHTML = ic("check") + "Downloaded";
    this.disabled = true;
    document.getElementById("toast").innerHTML = ic("check") + file + " saved to Downloads";
    document.title = m.name + " statement downloaded | Northline Bank";
  };
}
function bankTransfers() {
  document.title = "Pay & Transfer | Northline Bank";
  bankNav("transfers");
  content.innerHTML =
    '<div class="page-head"><h1>Pay & Transfer</h1></div><section class="card details"><h2 style="margin-bottom:12px">Move money</h2><p class="stamp">Transfers are disabled on this sample account.</p></section>' +
    foot;
}
function bankDialog(title, text) {
  let d = document.getElementById("bank-dialog");
  if (d) d.remove();
  d = document.createElement("dialog");
  d.id = "bank-dialog";
  d.innerHTML = "<h2>" + title + '</h2><p style="margin:12px 0 20px;color:#5d6b7e">' + text + '</p><button class="primary">Close</button>';
  document.body.appendChild(d);
  d.querySelector("button").onclick = () => d.close();
  d.showModal();
}
