import Foundation
import Vision
import ImageIO
import CoreGraphics

struct Out: Codable {
    var path: String
    var width: Int
    var height: Int
    var faces: [Face]
}
struct Face: Codable {
    var bbox: [Double]
    var regions: [String: [[Double]]]
}

func load(_ path: String) -> CGImage? {
    let url = URL(fileURLWithPath: path) as CFURL
    guard let src = CGImageSourceCreateWithURL(url, nil) else { return nil }
    return CGImageSourceCreateImageAtIndex(src, 0, nil)
}

var results: [Out] = []
for path in CommandLine.arguments.dropFirst() {
    guard let img = load(path) else { continue }
    let w = img.width, h = img.height
    let req = VNDetectFaceLandmarksRequest()
    let handler = VNImageRequestHandler(cgImage: img, options: [:])
    try? handler.perform([req])
    var faces: [Face] = []
    for obs in (req.results ?? []) {
        let bb = obs.boundingBox
        let bbox = [Double(bb.minX) * Double(w), Double(1 - bb.maxY) * Double(h), Double(bb.width) * Double(w), Double(bb.height) * Double(h)]
        var regions: [String: [[Double]]] = [:]
        if let lm = obs.landmarks {
            let pairs: [(String, VNFaceLandmarkRegion2D?)] = [
                ("leftEye", lm.leftEye), ("rightEye", lm.rightEye), ("outerLips", lm.outerLips), ("innerLips", lm.innerLips),
                ("nose", lm.nose), ("leftPupil", lm.leftPupil), ("rightPupil", lm.rightPupil),
            ]
            for (name, r) in pairs {
                guard let r = r else { continue }
                let pts = r.pointsInImage(imageSize: CGSize(width: w, height: h))
                regions[name] = pts.map { [Double($0.x), Double(h) - Double($0.y)] }
            }
        }
        faces.append(Face(bbox: bbox, regions: regions))
    }
    results.append(Out(path: path, width: w, height: h, faces: faces))
}
let enc = JSONEncoder()
enc.outputFormatting = [.sortedKeys]
FileHandle.standardOutput.write(try! enc.encode(results))
