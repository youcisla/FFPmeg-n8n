import json

# Read the workflow
with open(r'c:\Users\Y.chehboub\Downloads\n8n_FFPmeg\workflows\evolution_video.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 1. Update Cloudinary Delete node
for node in data['nodes']:
    if node['id'] == 'b03ad523-39dd-40f1-b7ec-4900820984be':  # Cloudinary Delete
        node['onError'] = 'continueErrorOutput'
        node['alwaysOutputData'] = True
        break

# 2. Update Cleanup Files node
for node in data['nodes']:
    if node['id'] == '3d336a52-0a18-46fa-9380-9b079fc60547':  # Cleanup Files
        node['onError'] = 'continueErrorOutput'
        node['alwaysOutputData'] = True
        break

# 3. Add Marker - Cloudinary Delete node
marker_cloudinary_delete = {
    "parameters": {
        "jsCode": "return [{ json: { marker: \"cloudinary_delete_done\" } }];"
    },
    "type": "n8n-nodes-base.code",
    "typeVersion": 2,
    "position": [-976, 1776],
    "id": "marker_cloudinary_delete",
    "name": "Marker - Cloudinary Delete"
}

# 4. Add Marker - Cleanup Files node
marker_cleanup_files = {
    "parameters": {
        "jsCode": "return [{ json: { marker: \"cleanup_files_done\" } }];"
    },
    "type": "n8n-nodes-base.code",
    "typeVersion": 2,
    "position": [-864, 1776],
    "id": "marker_cleanup_files",
    "name": "Marker - Cleanup Files"
}

# Add the new nodes
data['nodes'].append(marker_cloudinary_delete)
data['nodes'].append(marker_cleanup_files)

# 5. Rewire connections
# Cloudinary Delete -> Marker - Cloudinary Delete
data['connections']['Cloudinary Delete']['main'] = [[{
    "node": "Marker - Cloudinary Delete",
    "type": "main",
    "index": 0
}]]

# Marker - Cloudinary Delete -> Cleanup Files
data['connections']['Marker - Cloudinary Delete'] = {
    "main": [[{
        "node": "Cleanup Files",
        "type": "main",
        "index": 0
    }]]
}

# Cleanup Files -> Marker - Cleanup Files
data['connections']['Cleanup Files']['main'] = [[{
    "node": "Marker - Cleanup Files",
    "type": "main",
    "index": 0
}]]

# Marker - Cleanup Files -> Cleanup Poll Namespace
data['connections']['Marker - Cleanup Files'] = {
    "main": [[{
        "node": "Cleanup Poll Namespace",
        "type": "main",
        "index": 0
    }]]
}

# Write the updated workflow
with open(r'c:\Users\Y.chehboub\Downloads\n8n_FFPmeg\workflows\evolution_video.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(json.dumps(data, ensure_ascii=False, indent=2))
