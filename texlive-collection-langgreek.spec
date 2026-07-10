%global tl_name collection-langgreek
%global tl_revision 65038

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Greek
Group:		Publishing
URL:		https://www.ctan.org/pkg/collection-langgreek
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/collection-langgreek.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(babel-greek)
Requires:	texlive(begingreek)
Requires:	texlive(betababel)
Requires:	texlive(cbfonts)
Requires:	texlive(cbfonts-fd)
Requires:	texlive(collection-basic)
Requires:	texlive(gfsbaskerville)
Requires:	texlive(gfsporson)
Requires:	texlive(greek-fontenc)
Requires:	texlive(greek-inputenc)
Requires:	texlive(greekdates)
Requires:	texlive(greektex)
Requires:	texlive(greektonoi)
Requires:	texlive(hyphen-ancientgreek)
Requires:	texlive(hyphen-greek)
Requires:	texlive(ibycus-babel)
Requires:	texlive(ibygrk)
Requires:	texlive(kerkis)
Requires:	texlive(levy)
Requires:	texlive(lgreek)
Requires:	texlive(lgrmath)
Requires:	texlive(mkgrkindex)
Requires:	texlive(talos)
Requires:	texlive(teubner)
Requires:	texlive(xgreek)
Requires:	texlive(yannisgr)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Support for Greek.

