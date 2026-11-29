// node uri_demo.js
const value =
  "https://example.org:8443/api/v1/student-profile?id=304&group=%D0%9C3%D0%9E-304%D0%91%D0%92-26#results";

// 1) учебная регулярка
const uriRe = /^([a-z][a-z0-9+.-]*):\/\/([^:/?#]+)(?::(\d+))?([^?#]*)(?:\?([^#]*))?(?:#(.*))?$/i;
const m = value.match(uriRe);
console.log("--- regex ---");
console.log({ scheme: m[1], host: m[2], port: m[3], path: m[4], query: m[5], fragment: m[6] });

// 2) штатный парсер
const url = new URL(value);
console.log("--- URL ---");
console.log("protocol:", url.protocol);
console.log("hostname:", url.hostname);
console.log("port:", url.port);
console.log("pathname:", url.pathname);
console.log("search:", url.search);
console.log("hash:", url.hash);
for (const [key, val] of url.searchParams) console.log("query:", key, "=", val);

// percent-encoding
const group = "М3О-304БВ-26";
const encoded = encodeURIComponent(group);
console.log(group);
console.log(encoded);
console.log(decodeURIComponent(encoded));
