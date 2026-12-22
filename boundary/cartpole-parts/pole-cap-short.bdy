{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:pole-cap-short",
  "savedAt": "2026-12-12T18:39:22.199Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:53747:client-mv2js6mf",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 7,
            "id": "element:54010:client-mv2js6mf",
            "loopId": "loop:54011:client-mv2js6mf",
            "edgeId": "edge:54012:client-mv2js6mf"
          }
        ],
        "constraints": [],
        "patterns": []
      },
      {
        "id": "feature:54544:client-mv2js6mf",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:53747:client-mv2js6mf",
        "extent": "dimension",
        "offset": 0,
        "length": 2.5,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:54855:client-mv2js6mf",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:54544:client-mv2js6mf",
            "sketchId": "sketch:53747:client-mv2js6mf",
            "loopId": "loop:54011:client-mv2js6mf",
            "side": "end"
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            0,
            5
          ],
          "normal": [
            0,
            0,
            1
          ],
          "xAxis": [
            1,
            0,
            0
          ],
          "yAxis": [
            0,
            1,
            0
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 4.05,
            "id": "element:55867:client-mv2js6mf",
            "loopId": "loop:55868:client-mv2js6mf",
            "edgeId": "edge:55869:client-mv2js6mf"
          }
        ],
        "constraints": [
          {
            "id": "constraint:56114:client-mv2js6mf",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:55867:client-mv2js6mf",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:56495:client-mv2js6mf",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:54855:client-mv2js6mf",
        "extent": "dimension",
        "offset": 0,
        "length": 1.5,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:783:client-mv352djw",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:54544:client-mv2js6mf",
            "sketchId": "sketch:53747:client-mv2js6mf",
            "loopId": "loop:54011:client-mv2js6mf",
            "side": "start"
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            0,
            0
          ],
          "normal": [
            0,
            0,
            -1
          ],
          "xAxis": [
            -1,
            0,
            0
          ],
          "yAxis": [
            0,
            1,
            0
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 2.05,
            "id": "element:966:client-mv352djw",
            "loopId": "loop:967:client-mv352djw",
            "edgeId": "edge:968:client-mv352djw"
          }
        ],
        "constraints": [
          {
            "id": "constraint:1159:client-mv352djw",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:966:client-mv352djw",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:1430:client-mv352djw",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:783:client-mv352djw",
        "extent": "dimension",
        "offset": 0,
        "length": 1,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      }
    ],
    "parameters": [],
    "groups": [],
    "assemblyComponents": [],
    "assemblyPlacements": [],
    "assemblyJoints": []
  }
}
