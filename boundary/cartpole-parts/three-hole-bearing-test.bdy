{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:three-hole-bearing-test",
  "savedAt": "2026-12-12T18:39:23.858Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:611:client-mtf5jklr",
        "name": "Bearing test block profile",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "id": "element:613:client-mtf5jklr",
            "kind": "rectangle",
            "p1": [
              -3.9816435118971317e-8,
              0
            ],
            "p2": [
              71.99999993529978,
              32
            ],
            "loopId": "loop:620:client-mtf5jklr",
            "edgeIds": [
              "edge:621:client-mtf5jklr",
              "edge:622:client-mtf5jklr",
              "edge:623:client-mtf5jklr",
              "edge:624:client-mtf5jklr"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:614:client-mtf5jklr",
            "type": "fixed",
            "pt": {
              "elementIndex": 0,
              "elementId": "element:613:client-mtf5jklr",
              "vertex": "p1"
            },
            "x": 0,
            "y": 0
          },
          {
            "id": "constraint:615:client-mtf5jklr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:613:client-mtf5jklr",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:613:client-mtf5jklr",
              "vertex": "p2"
            },
            "distance": 72,
            "distanceExpression": "length",
            "mode": "horizontal"
          },
          {
            "id": "constraint:616:client-mtf5jklr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:613:client-mtf5jklr",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:613:client-mtf5jklr",
              "vertex": "p4"
            },
            "distance": 32,
            "distanceExpression": "width",
            "mode": "vertical"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:612:client-mtf5jklr",
        "name": "Bearing test block",
        "type": "extrude",
        "sketchId": "sketch:611:client-mtf5jklr",
        "operation": "add",
        "extent": "dimension",
        "offset": 0,
        "length": 12,
        "lengthExpression": "height",
        "secondLength": 0,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:bearing_fit_test_final",
        "name": "Bearing fit test sketch",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "id": "el:left",
            "kind": "circle",
            "center": [
              13,
              16
            ],
            "radius": 10.9,
            "loopId": "loop:700:client-mtfayr9x",
            "edgeId": "edge:701:client-mtfayr9x"
          },
          {
            "id": "el:mid",
            "kind": "circle",
            "center": [
              36,
              16
            ],
            "radius": 10.95,
            "loopId": "loop:702:client-mtfayr9x",
            "edgeId": "edge:703:client-mtfayr9x"
          },
          {
            "id": "el:right",
            "kind": "circle",
            "center": [
              59,
              16
            ],
            "radius": 11,
            "loopId": "loop:704:client-mtfayr9x",
            "edgeId": "edge:705:client-mtfayr9x"
          }
        ],
        "constraints": [
          {
            "id": "c:left_d",
            "type": "radial_dim",
            "elementId": "el:left",
            "elementIndex": 0,
            "radius": 10.9,
            "radiusExpression": "seat_d_lo / 2"
          },
          {
            "id": "c:mid_d",
            "type": "radial_dim",
            "elementId": "el:mid",
            "elementIndex": 1,
            "radius": 10.95,
            "radiusExpression": "seat_d_mid / 2"
          },
          {
            "id": "c:right_d",
            "type": "radial_dim",
            "elementId": "el:right",
            "elementIndex": 2,
            "radius": 11,
            "radiusExpression": "seat_d_hi / 2"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:bearing_fit_test_cut_final",
        "name": "Bearing fit test cut",
        "type": "extrude",
        "sketchId": "sketch:bearing_fit_test_final",
        "operation": "remove",
        "extent": "through_all",
        "offset": 0,
        "length": 12,
        "secondLength": 0,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:bearing_fit_markers_v2",
        "name": "Bearing fit markers",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "id": "dot1",
            "kind": "circle",
            "center": [
              13,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1721:client-mtfayr9x",
            "edgeId": "edge:1722:client-mtfayr9x"
          },
          {
            "id": "dot2a",
            "kind": "circle",
            "center": [
              34.5,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1723:client-mtfayr9x",
            "edgeId": "edge:1724:client-mtfayr9x"
          },
          {
            "id": "dot2b",
            "kind": "circle",
            "center": [
              37.5,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1725:client-mtfayr9x",
            "edgeId": "edge:1726:client-mtfayr9x"
          },
          {
            "id": "dot3a",
            "kind": "circle",
            "center": [
              56,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1727:client-mtfayr9x",
            "edgeId": "edge:1728:client-mtfayr9x"
          },
          {
            "id": "dot3b",
            "kind": "circle",
            "center": [
              59,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1729:client-mtfayr9x",
            "edgeId": "edge:1730:client-mtfayr9x"
          },
          {
            "id": "dot3c",
            "kind": "circle",
            "center": [
              62,
              2.5
            ],
            "radius": 1,
            "loopId": "loop:1731:client-mtfayr9x",
            "edgeId": "edge:1732:client-mtfayr9x"
          }
        ],
        "constraints": [],
        "patterns": []
      },
      {
        "id": "feature:bearing_fit_markers_cut_v2",
        "name": "Bearing fit markers cut",
        "type": "extrude",
        "sketchId": "sketch:bearing_fit_markers_v2",
        "operation": "remove",
        "extent": "dimension",
        "offset": 0,
        "length": 0.6,
        "secondLength": 0,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      }
    ],
    "parameters": [
      {
        "id": "parameter:617:client-mtf5jklr",
        "name": "length",
        "expression": "72",
        "ownerId": "group:610:client-mtf5jklr",
        "value": 72
      },
      {
        "id": "parameter:618:client-mtf5jklr",
        "name": "width",
        "expression": "32",
        "ownerId": "group:610:client-mtf5jklr",
        "value": 32
      },
      {
        "id": "parameter:619:client-mtf5jklr",
        "name": "height",
        "expression": "12",
        "ownerId": "group:610:client-mtf5jklr",
        "value": 12
      },
      {
        "id": "param:seat_d_lo_final",
        "name": "seat_d_lo",
        "expression": "21.8",
        "ownerId": "group:bearing_fit_test_features_final",
        "value": 21.8
      },
      {
        "id": "param:seat_d_mid_final",
        "name": "seat_d_mid",
        "expression": "21.9",
        "ownerId": "group:bearing_fit_test_features_final",
        "value": 21.9
      },
      {
        "id": "param:seat_d_hi_final",
        "name": "seat_d_hi",
        "expression": "22.0",
        "ownerId": "group:bearing_fit_test_features_final",
        "value": 22
      }
    ],
    "groups": [],
    "assemblyComponents": [],
    "assemblyPlacements": [],
    "assemblyJoints": []
  }
}
