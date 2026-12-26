// equirectangular land masks + region maps from Natural Earth (public domain) via world-atlas
const fs=require('fs'),G='/tmp/claude-0/s/989922853857/scratchpad/geo/node_modules/',tj=require(G+'topojson-client');const c=JSON.parse(fs.readFileSync(G+'world-atlas/countries-10m.json'));
const f=tj.feature(c,c.objects.countries).features.map(q=>({n:q.properties.name,g:q.geometry?(q.geometry.type=='Polygon'?[q.geometry.coordinates]:q.geometry.coordinates):[]}));fs.writeFileSync(process.argv[2],JSON.stringify(f));
