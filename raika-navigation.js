/* Shared navigation: native disclosures, responsive toggle, keyboard dismissal. */
(function(){
  const header=document.getElementById("raika-site-header");
  if(!header)return;
  const nav=header.querySelector("#raika-main-nav");
  const toggle=header.querySelector(".raika-menu-toggle");
  const groups=Array.from(nav.querySelectorAll("details"));
  const mobile=window.matchMedia("(max-width: 900px)");
  function closeGroups(except){groups.forEach(function(group){if(group!==except)group.open=false;});}
  function setMenu(open){toggle.setAttribute("aria-expanded",String(open));nav.hidden=mobile.matches&&!open;if(!open)closeGroups();}
  function sync(){const focused=nav.contains(document.activeElement);toggle.hidden=!mobile.matches;setMenu(false);if(mobile.matches&&focused)toggle.focus();}
  function active(){const path=location.pathname.split("/").pop()||"index.html";const hash=location.hash;nav.querySelectorAll("a").forEach(function(link){const url=new URL(link.href,location.href);const target=url.pathname.split("/").pop()||"index.html";if(url.origin===location.origin&&target===path&&((url.hash&&url.hash===hash)||(!url.hash&&path!=="index.html"))){link.setAttribute("aria-current",url.hash?"location":"page");}else{link.removeAttribute("aria-current");}});groups.forEach(function(group){if(group.querySelector("[aria-current]"))group.setAttribute("data-current-group","true");else group.removeAttribute("data-current-group");});}
  groups.forEach(function(group){group.querySelector("summary").addEventListener("click",function(){if(!group.open)closeGroups(group);});});
  toggle.addEventListener("click",function(){setMenu(toggle.getAttribute("aria-expanded")!=="true");});
  nav.addEventListener("click",function(event){if(event.target.closest("a")){if(mobile.matches){setMenu(false);toggle.focus({preventScroll:true});}else{const group=event.target.closest("details");closeGroups();if(group)group.querySelector("summary").focus({preventScroll:true});}}});
  document.addEventListener("click",function(event){if(!header.contains(event.target)){if(mobile.matches&&toggle.getAttribute("aria-expanded")==="true")setMenu(false);else closeGroups();}});
  header.addEventListener("keydown",function(event){if(event.key!=="Escape")return;const open=groups.find(function(group){return group.open;});if(open){event.preventDefault();open.open=false;open.querySelector("summary").focus();}else if(mobile.matches&&toggle.getAttribute("aria-expanded")==="true"){event.preventDefault();setMenu(false);toggle.focus();}});
  if(mobile.addEventListener)mobile.addEventListener("change",sync);else mobile.addListener(sync);
  window.addEventListener("hashchange",active);
  sync();active();
})();
