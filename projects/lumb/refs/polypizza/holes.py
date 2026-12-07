import bpy,bmesh,sys
for p in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=p)
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        bm=bmesh.new(); bm.from_mesh(o.data)
        b=[e for e in bm.edges if e.is_boundary]; nm=[e for e in bm.edges if not e.is_manifold and not e.is_boundary]
        bm.verts.ensure_lookup_table()
        loops=0; seen=set()
        for e in b:
            if e in seen: continue
            loops+=1; st=[e]
            while st:
                x=st.pop()
                if x in seen: continue
                seen.add(x)
                for v in x.verts:
                    for y in v.link_edges:
                        if y.is_boundary and y not in seen: st.append(y)
        print("R",p.split('/')[-1],o.name,"tris",len(o.data.polygons),"boundary_edges",len(b),"hole_loops",loops,"nonmanifold",len(nm),"dims",tuple(round(x,2) for x in o.dimensions))
