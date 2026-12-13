// All mail on this recording page is fictitious. Send stores the message locally.
const ic = (name) =>
  '<i class="ic" style="--i:url(assets/icons/' + name + '.svg)"></i>';
const MARK =
  '<svg viewBox="0 0 34 26" aria-hidden="true"><rect x="1" y="3" width="28" height="22" rx="5" fill="#0b57d0"/><path d="M4.5 8l10.5 7.6L25.5 8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="28" cy="5.5" r="5" fill="#f28b5b" stroke="#f6f8fc" stroke-width="2"/></svg>';
const messages = [
  ["Professor Lee", "Lecture 9 notes", "Slides and the reading list for Thursday are posted.", "10:42 AM", true],
  ["Sam Okafor", "Lunch on Friday?", "There's a new ramen place near the library, want to try it?", "9:18 AM", true],
  ["SFU Library", "Your hold is ready", "Designing Interfaces (3rd ed.) is waiting at the front desk.", "Nov 13", false],
  ["Student Society", "November events on campus", "Board game night, the climbing wall and a pancake breakfast.", "Nov 12", false],
  ["Priya Shah", "Group project", "I pushed the draft to our shared folder. Can you check section 2?", "Nov 11", false],
  ["Campus Rec", "Your court booking", "Badminton, Court 3, Saturday 2:00 PM. See you there.", "Nov 10", false],
  ["Mom", "Thanksgiving photos", "Here are the ones from the cabin. The dog photobombed every single one.", "Nov 9", false],
  ["Registrar", "Spring course registration", "Your registration window opens on November 24 at 9:00 AM.", "Nov 8", false],
  ["Jordan Lee", "Notes from Tuesday", "Thanks for covering for me. I owe you a coffee.", "Nov 7", false],
  ["Co-op Office", "Interview prep workshop", "Practice interviews with employers next Wednesday in the career hub.", "Nov 6", false],
  ["Bookstore", "Your order has shipped", "Order #20481 is on its way and should arrive in 2 to 3 days.", "Nov 5", false],
  ["Professor Lee", "Midterm grades posted", "Grades are on the course page. Office hours are Thursday 2 to 4.", "Nov 4", false],
];
function mailStart() {
  document.body.className = "mail";
  document.title = "Inbox (2) | Mail";
  document.body.innerHTML =
    '<div class="top"><button class="round" aria-label="Main menu">' + ic("menu") + '</button><div class="brand">' + MARK +
    '<span>Mail</span></div><div class="search" role="search">' + ic("search") + "Search mail</div>" +
    '<div class="end"><button class="round" aria-label="Support">' + ic("circle-help") + '</button><button class="round" aria-label="Settings">' + ic("settings") +
    '</button><button class="round" aria-label="Apps">' + ic("grid-3x3") + '</button><span class="avatar">AM</span></div></div>' +
    '<nav><button id="compose">' + ic("pencil") + "Compose</button>" +
    '<button class="item active">' + ic("inbox") + "<span>Inbox</span><span class=\"n\">2</span></button>" +
    '<button class="item">' + ic("star") + "<span>Starred</span></button>" +
    '<button class="item">' + ic("clock") + "<span>Snoozed</span></button>" +
    '<button class="item">' + ic("send") + "<span>Sent</span></button>" +
    '<button class="item">' + ic("file-text") + "<span>Drafts</span></button>" +
    "<h3>Labels</h3>" +
    '<button class="item">' + ic("tag") + "<span>Classes</span></button>" +
    '<button class="item">' + ic("tag") + "<span>Clubs</span></button></nav>" +
    '<main class="panel"><div class="toolbar"><span class="box"></span>' + ic("chevron-down") + '<span class="round">' + ic("refresh-cw") +
    '</span><span class="round">' + ic("ellipsis-vertical") + '</span><span class="count">1–12 of 12</span></div>' +
    '<div class="cats"><div class="on">' + ic("inbox") + "Primary</div><div>" + ic("tag") + "Promotions</div><div>" + ic("users") + "Social</div></div>" +
    messages
      .map(
        ([from, subject, snippet, time, unread]) =>
          '<div class="row' + (unread ? " unread" : "") + '"><span class="box"></span>' + ic("star").replace('class="ic"', 'class="ic star"') +
          '<span class="from">' + from + '</span><span class="what"><b>' + subject + "</b><span> - " + snippet + "</span></span><time>" + time + "</time></div>",
      )
      .join("") +
    "</main>";
  document.getElementById("compose").onclick = compose;
}
function compose() {
  if (document.getElementById("message-form")) return;
  document.title = "New Message | Mail";
  const form = document.createElement("form");
  form.className = "composer";
  form.id = "message-form";
  form.innerHTML =
    "<header>New Message<span class=\"tools\">" + ic("minus") + ic("maximize-2") + ic("x") + "</span></header>" +
    '<label class="field">To<input id="to" aria-label="To recipients" type="email"></label>' +
    '<label class="field"><input id="subject" aria-label="Subject" placeholder="Subject"></label>' +
    '<textarea id="body" aria-label="Message Body"></textarea>' +
    '<footer><button type="button" id="send">Send</button>' + ic("paperclip") + ic("link") + ic("smile") + ic("image") +
    '<span class="trash">' + ic("trash-2") + "</span></footer>";
  document.body.appendChild(form);
  document.getElementById("send").onclick = send;
}
function send() {
  const to = document.getElementById("to").value;
  const subject = document.getElementById("subject").value;
  const body = document.getElementById("body").value;
  if (!to || !subject || !body) return;
  window.sentMessage = { to, subject, body };
  document.getElementById("message-form").remove();
  document.title = "Message sent to " + to + " | Mail";
  const toast = document.createElement("div");
  toast.className = "toast";
  toast.setAttribute("role", "status");
  toast.innerHTML = "<span>Message sent</span><b>Undo</b><b>View message</b>";
  document.body.appendChild(toast);
}
