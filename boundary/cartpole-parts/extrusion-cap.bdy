{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:extrusion-cap",
  "savedAt": "2026-12-12T18:39:18.361Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:2499:client-mrlg4i7u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:35365:client-mqp9c42q",
            "family": "imported_faces",
            "member": 55
          },
          "localOrigin": [
            1.2434497875801753e-14,
            -7.105427357601002e-15
          ],
          "origin": [
            -1.189326415129699e-14,
            -7.434580254611189e-15,
            0
          ],
          "normal": [
            0,
            0,
            -1
          ],
          "xAxis": [
            1,
            0,
            0
          ],
          "yAxis": [
            0,
            -1,
            0
          ],
          "referenceMode": "snapshot"
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -13.000000000000004,
              -22.999999999003442
            ],
            "p2": [
              13.000000000000004,
              23.00000000099654
            ],
            "id": "element:3329:client-mrlg4i7u",
            "loopId": "loop:3330:client-mrlg4i7u",
            "edgeIds": [
              "edge:3331:client-mrlg4i7u",
              "edge:3332:client-mrlg4i7u",
              "edge:3333:client-mrlg4i7u",
              "edge:3334:client-mrlg4i7u"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:3335:client-mrlg4i7u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3329:client-mrlg4i7u",
              "edge": 0
            }
          },
          {
            "id": "constraint:3336:client-mrlg4i7u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3329:client-mrlg4i7u",
              "edge": 2
            }
          },
          {
            "id": "constraint:3337:client-mrlg4i7u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3329:client-mrlg4i7u",
              "edge": 1
            }
          },
          {
            "id": "constraint:3338:client-mrlg4i7u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3329:client-mrlg4i7u",
              "edge": 3
            }
          },
          {
            "id": "constraint:4357:client-mrlg4i7u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:3329:client-mrlg4i7u",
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
        "id": "feature:5669:client-mrlg4i7u",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:2499:client-mrlg4i7u",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": true
      },
      {
        "id": "sketch:7483:client-mrlg4i7u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:5669:client-mrlg4i7u",
            "sketchId": "sketch:2499:client-mrlg4i7u",
            "loopId": "loop:3330:client-mrlg4i7u",
            "side": "end"
          },
          "localOrigin": [
            0,
            -9.965503977582557e-10
          ],
          "origin": [
            4.440892098500626e-16,
            -9.965491338120431e-10,
            20
          ],
          "normal": [
            0,
            0,
            1
          ],
          "xAxis": [
            -1,
            0,
            0
          ],
          "yAxis": [
            0,
            -1,
            0
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -10.499999999999998,
              -20.50000000064085
            ],
            "p2": [
              10.499999999999998,
              20.49999999935916
            ],
            "id": "element:7869:client-mrlg4i7u",
            "loopId": "loop:7870:client-mrlg4i7u",
            "edgeIds": [
              "edge:7871:client-mrlg4i7u",
              "edge:7872:client-mrlg4i7u",
              "edge:7873:client-mrlg4i7u",
              "edge:7874:client-mrlg4i7u"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:7875:client-mrlg4i7u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7869:client-mrlg4i7u",
              "edge": 0
            }
          },
          {
            "id": "constraint:7876:client-mrlg4i7u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7869:client-mrlg4i7u",
              "edge": 2
            }
          },
          {
            "id": "constraint:7877:client-mrlg4i7u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7869:client-mrlg4i7u",
              "edge": 1
            }
          },
          {
            "id": "constraint:7878:client-mrlg4i7u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7869:client-mrlg4i7u",
              "edge": 3
            }
          },
          {
            "id": "constraint:8235:client-mrlg4i7u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:7869:client-mrlg4i7u",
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
        "id": "feature:8576:client-mrlg4i7u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:7483:client-mrlg4i7u",
        "extent": "dimension",
        "offset": 0,
        "length": 15,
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
