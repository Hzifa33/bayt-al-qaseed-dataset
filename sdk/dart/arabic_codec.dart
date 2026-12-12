import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

/// Reference lossless 1-byte Arabic (`arabic1b`) codec for Flutter / Dart apps
/// using the Compact Mobile SQLite edition (`bayt-al-qaseed-compact.db.xz`).
///
/// Encoding layout:
///  - `0x00..0x7E` -> ASCII directly (including `\t` between hemistichs and `\n` between verses)
///  - `0x80..0xFF` -> Arabic Unicode block `U+0600..U+067F`
///  - `0x7F <len> <utf8...>` -> escape sequence for any other Unicode codepoint
class ArabicCodec {
  ArabicCodec._();

  static String unpack(Uint8List data, [int offset = 0, int? length]) {
    final end = length == null ? data.length : offset + length;
    if (offset < 0 || end > data.length || offset >= end) return '';
    final sb = StringBuffer();
    var i = offset;
    while (i < end) {
      final b = data[i];
      if (b < 0x7F) {
        sb.writeCharCode(b);
        i++;
      } else if (b >= 0x80) {
        sb.writeCharCode(0x0600 + (b & 0x7F));
        i++;
      } else {
        if (i + 1 >= end) break;
        final ln = data[i + 1];
        final sliceEnd = (i + 2 + ln <= end) ? i + 2 + ln : end;
        sb.write(utf8.decode(Uint8List.sublistView(data, i + 2, sliceEnd)));
        i = sliceEnd;
      }
    }
    return sb.toString();
  }

  static Uint8List decodeBlock(Uint8List rawBlob, {required bool isRaw}) {
    if (isRaw) return rawBlob;
    final decoded = zlib.decode(rawBlob);
    return decoded is Uint8List ? decoded : Uint8List.fromList(decoded);
  }

  static String decodeCompressedBio(Uint8List? bioZ) {
    if (bioZ == null || bioZ.isEmpty) return '';
    final decoded = zlib.decode(bioZ);
    final bytes = decoded is Uint8List ? decoded : Uint8List.fromList(decoded);
    return unpack(bytes);
  }
}
